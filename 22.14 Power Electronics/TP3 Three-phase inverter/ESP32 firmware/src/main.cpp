/**********************************************************************************
  @file     main.cpp
  @brief    ESP32 Application that uses MCPWM to generate PWM with sine modulation
  @author   Grupo Nº1
 *********************************************************************************/
#include <Arduino.h>
#include "MCPWM.h"

//Potenciometro
#define PIN_POTE (GPIO_NUM_34)

//ADC
#define RES_ADC 12
#define MIN_ADC_VALUE 0
#define MAX_ADC_VALUE ((1 << RES_ADC) - 1)

//Limites de frecuencia senoidal (Hz)
#define MIN_FREC  40
#define MAX_FREC  60
#define FREC_BASE 50.0f

//Limites para el mf
#define MIN_MF 333
#define MAX_MF 500

//Setup
void setup(void)
{
  Serial.begin(9600);

  Init_MCPWM(); //Init MCPWM

  Start_MCPWM(); //Start PWM Generation

  analogReadResolution(RES_ADC); //ADC de 12b (0-4095)
}

//Loop
void loop(void)
{
  /*
  //Setear frecuencia fija
  set_mf(555);
  delay(1000);
  */

  //Leer valor del pote con un smoothing filter
  float alpha = 0.1f;
  static float smooth = 0;
  static bool first_read = true;

  int lectura_pote = analogRead(PIN_POTE);
  if (first_read) 
  {
    smooth = lectura_pote;
    first_read = false;
  } else 
  {
    smooth = alpha * lectura_pote + (1 - alpha) * smooth;
  }

  int frec = map((int)smooth, MIN_ADC_VALUE, MAX_ADC_VALUE, MIN_FREC, MAX_FREC);

  //Calcular mf
  int new_mf = map(frec, MIN_FREC, MAX_FREC, MIN_MF, MAX_MF);

  //Asegurar que sea impar y múltiplo de 3
  if (new_mf % 2 == 0) new_mf += 1;
  while (new_mf % 3 != 0) new_mf += 2;
  new_mf = constrain(new_mf, MIN_MF, MAX_MF);

  //Calcular ma para mantener V/f constante
  float new_ma = (float)frec / FREC_BASE;
  new_ma = constrain(new_ma, 0.0f, 1.0f); 

  //Aplicar cambios
  set_mf(new_mf);
  set_ma(new_ma);

  //Serial.printf("Frec: %d Hz | mf: %d | ma: %.2f\n", frec, new_mf, new_ma);
  //Serial.printf("Raw ADC: %d\n", lectura_pote);
  delay(3000);
}
