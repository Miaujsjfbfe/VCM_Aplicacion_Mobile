package com.losdebuggers.oftapp.data

data class ExamenDto(
    val id: Long = 0,
    val categoria: String,
    val titulo: String,
    val indicacionesMedicas: String,
    val medico: String,
    val fecha: String,
    val archivoPdf: String,
    val rutPaciente: String
)

