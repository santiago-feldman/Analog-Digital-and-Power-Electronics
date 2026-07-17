/**********************************************************************************
  @file     pwm_gen.cpp
  @brief    PWM with sine modulation driver functions
  @author   Grupo Nº1
 *********************************************************************************/
#include <Arduino.h>
#include "sine_wave.h"
#include "MCPWM.h"

//ESP 
#include "esp_system.h"
#include "esp_attr.h"

//MCPWM
#include "driver/mcpwm.h"
#include "soc/mcpwm_reg.h"
#include "soc/mcpwm_struct.h"

static uint32_t mf = 111;
static volatile float ma = 0.5f;

static float portadora = 25000.0f;
static float portadora_real = 0.0f;
static int sample_offset = 1;

//Configuración Inicial para los Timers
static mcpwm_config_t timerConf = {.frequency = mf*50*2, .cmpr_a = 50.0, .cmpr_b = 50.0, .duty_mode = MCPWM_DUTY_MODE_0, .counter_mode = MCPWM_UP_DOWN_COUNTER};

//Configuración de los pines de salida
static mcpwm_pin_config_t pinConfig = {.mcpwm0a_out_num = FASE_R_HIGH_PIN,
                                       .mcpwm0b_out_num = FASE_R_LOW_PIN,
                                       .mcpwm1a_out_num = FASE_S_HIGH_PIN,
                                       .mcpwm1b_out_num = FASE_S_LOW_PIN,
                                       .mcpwm2a_out_num = FASE_T_HIGH_PIN,
                                       .mcpwm2b_out_num = FASE_T_LOW_PIN};

//Configuración para la Sincronización Inicial de los Timers                           
static mcpwm_sync_config_t sync0_conf = {.sync_sig = MCPWM_SELECT_NO_INPUT, .timer_val = 0, .count_direction = MCPWM_TIMER_DIRECTION_UP};
static mcpwm_sync_config_t sync1_conf = {.sync_sig = MCPWM_SELECT_TIMER0_SYNC, .timer_val = 0, .count_direction = MCPWM_TIMER_DIRECTION_UP};
static mcpwm_sync_config_t sync2_conf = {.sync_sig = MCPWM_SELECT_TIMER0_SYNC, .timer_val = 0, .count_direction = MCPWM_TIMER_DIRECTION_UP};

//Callback a llamar en cada IRQ
static void IRAM_ATTR mcpwm_callback(void *);

//init_mcpwm
void Init_MCPWM(void)
{
    //Set Pins
    mcpwm_set_pin(MCPWM_UNIT_0, &pinConfig);

    //Inicialización de los temporizadores
    mcpwm_init(MCPWM_UNIT_0, MCPWM_TIMER_0, &timerConf);
    mcpwm_init(MCPWM_UNIT_0, MCPWM_TIMER_1, &timerConf);
    mcpwm_init(MCPWM_UNIT_0, MCPWM_TIMER_2, &timerConf);

    //Seteo de los tiempos muertos para los 3 timers (5 ciclos delay para el rise y 5 para el fall)
    //Es crucial para que los 2 transistores no esten encendidos al mismo tiempo (shoot-through)
    mcpwm_deadtime_enable(MCPWM_UNIT_0, MCPWM_TIMER_0, MCPWM_ACTIVE_HIGH_COMPLIMENT_MODE, 5, 5);
    mcpwm_deadtime_enable(MCPWM_UNIT_0, MCPWM_TIMER_1, MCPWM_ACTIVE_HIGH_COMPLIMENT_MODE, 5, 5);
    mcpwm_deadtime_enable(MCPWM_UNIT_0, MCPWM_TIMER_2, MCPWM_ACTIVE_HIGH_COMPLIMENT_MODE, 5, 5);

    //Sincronización Inicial de los Timers
    mcpwm_sync_configure(MCPWM_UNIT_0, MCPWM_TIMER_0, &sync0_conf);
    mcpwm_sync_configure(MCPWM_UNIT_0, MCPWM_TIMER_1, &sync1_conf);
    mcpwm_sync_configure(MCPWM_UNIT_0, MCPWM_TIMER_2, &sync2_conf);

    //Envia señal de sincronización para sincronizar los Timers
    mcpwm_set_timer_sync_output(MCPWM_UNIT_0, MCPWM_TIMER_0, MCPWM_SWSYNC_SOURCE_TEZ);

    //Offset para la LUT
    sample_offset = (int)round(((float)LUT_SIZE) / (float)mf);

    //ISR Setting
    mcpwm_isr_register(MCPWM_UNIT_0, mcpwm_callback, NULL, ESP_INTR_FLAG_IRAM, NULL);

    //Enable TEZ Interrupts --> IRQ cuando el contador llegue a 0
    MCPWM0.int_ena.timer0_tez_int_ena = 1;
}

//Inicia los Timers, y activa las salidas
void Start_MCPWM(void)
{
    mcpwm_start(MCPWM_UNIT_0, MCPWM_TIMER_0);
    mcpwm_start(MCPWM_UNIT_0, MCPWM_TIMER_1);
    mcpwm_start(MCPWM_UNIT_0, MCPWM_TIMER_2);
    return;
}

//Detiene los Timers
void stop_gen(void)
{
    mcpwm_stop(MCPWM_UNIT_0, MCPWM_TIMER_0);
    return;
}

//Setter mf
void set_mf(int new_mf)
{
    mf = new_mf;
    mcpwm_set_frequency(MCPWM_UNIT_0, MCPWM_TIMER_0, mf * 50 * 2); //Frecuencia portadora de los 3 timers
    mcpwm_set_frequency(MCPWM_UNIT_0, MCPWM_TIMER_1, mf * 50 * 2);
    mcpwm_set_frequency(MCPWM_UNIT_0, MCPWM_TIMER_2, mf * 50 * 2);
    sample_offset = (int)round(((float)LUT_SIZE) / (float)mf);     //Nueva frecuencia de la senoidal
}

//Setter ma
void set_ma(float new_ma)
{
    if (new_ma > 1.0f) 
    {
        new_ma = 1.0f;
    }
    else if (new_ma < 0.0f) 
    {
        new_ma = 0.0f;
    }
    else
    {
        ma = new_ma;
    }
}

//ISR Callback
static void IRAM_ATTR mcpwm_callback(void *)
{
    //Valores Iniciales de los contadores y dutys
    static int counterR = 0;
    static int counterS = (LUT_SIZE - 1) / 3;
    static int counterT = (LUT_SIZE - 1) / 3 * 2;
    static float dutyR = 0.0f;
    static float dutyS = 0.0f;
    static float dutyT = 0.0f;

    //Cuando el contador llego a 0
    if (MCPWM0.int_st.timer0_tez_int_st)
    {
        //Clear Interrupt Flag
        MCPWM0.int_clr.timer0_tez_int_clr = 1; 

        float ma_copy = ma;

        //dutyR = 50.0f;  //Fuerza 50 DC para ver frec de la portadora me da 29.326kHz
        dutyR = (sine_lut[counterR] * ma_copy) + 50.0f;  //25 a 75  
        dutyS = (sine_lut[counterS] * ma_copy) + 50.0f;  
        dutyT = (sine_lut[counterT] * ma_copy) + 50.0f;  

        //Asegura DC no negativos
        dutyR = dutyR < 0 ? 0 : dutyR;
        dutyS = dutyS < 0 ? 0 : dutyS;
        dutyT = dutyT < 0 ? 0 : dutyT;

        //Setea los dutys
        mcpwm_set_duty(MCPWM_UNIT_0, MCPWM_TIMER_0, MCPWM_GEN_A, dutyR);
        mcpwm_set_duty(MCPWM_UNIT_0, MCPWM_TIMER_0, MCPWM_GEN_B, dutyR);
        mcpwm_set_duty(MCPWM_UNIT_0, MCPWM_TIMER_1, MCPWM_GEN_A, dutyS);
        mcpwm_set_duty(MCPWM_UNIT_0, MCPWM_TIMER_1, MCPWM_GEN_B, dutyS);
        mcpwm_set_duty(MCPWM_UNIT_0, MCPWM_TIMER_2, MCPWM_GEN_A, dutyT);
        mcpwm_set_duty(MCPWM_UNIT_0, MCPWM_TIMER_2, MCPWM_GEN_B, dutyT);

        //Avanza punteros de la LUT
        counterR = (counterR + sample_offset >= LUT_SIZE - 1) ? counterR + sample_offset - LUT_SIZE - 1 : counterR + sample_offset;
        counterS = (counterS + sample_offset >= LUT_SIZE - 1) ? counterS + sample_offset - LUT_SIZE - 1 : counterS + sample_offset;
        counterT = (counterT + sample_offset >= LUT_SIZE - 1) ? counterT + sample_offset - LUT_SIZE - 1 : counterT + sample_offset;
    }
}



