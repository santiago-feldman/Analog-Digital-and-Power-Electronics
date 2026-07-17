/**********************************************************************************
  @file     sine_lut.h
  @brief    Sine Look Up Table driver header
  @author   Grupo Nº1
 *********************************************************************************/
#ifndef SINE_LUT_H
#define SINE_LUT_H

#include <stdint.h>
#include <stdbool.h>

//Look Up Table Size
#define LUT_SIZE 555

//Look Up Table
extern const float sine_lut[LUT_SIZE];

#endif
