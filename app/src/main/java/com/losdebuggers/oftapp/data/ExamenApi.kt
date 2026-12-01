package com.losdebuggers.oftapp.data

import java.util.List;
import retrofit2.http.*;

interface ExamenApi {
    @GET("api/v1/examenes")
    suspend fun listarTodos(): List<ExamenDto>

    @POST("api/v1/examenes")
    suspend fun crear(@Body examen: ExamenDto): ExamenDto
}