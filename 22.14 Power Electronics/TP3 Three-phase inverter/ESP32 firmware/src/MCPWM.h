/**********************************************************************************
  @file     pwm_gen.h
  @brief    PWM with sine modulation driver header
  @author   Grupo Nº1
 *********************************************************************************/
#ifndef PWM_GEN_H
#define PWM_GEN_H

#include "pins.h"

/**
 * @brief Initialize MCPWM
 */
void Init_MCPWM(void);

/**
 * @brief Inicia los Timers, y activa las salidas
 */
void Start_MCPWM(void);

/**
 * @brief Detiene los Timers
 */
void stop_gen(void);

/**
 * @brief Setters for mf and ma
 */
void set_mf(int new_mf);
void set_ma(float new_ma);

#endif

