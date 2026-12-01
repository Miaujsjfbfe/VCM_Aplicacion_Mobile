package com.losdebuggers.oftapp.data

import com.google.gson.JsonObject
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory
import retrofit2.http.Body
import retrofit2.http.GET
import retrofit2.http.POST
import retrofit2.http.Path

interface OftAppBackendApi {
    @GET("api/v1/examenes")
    suspend fun obtenerExamenes(): List<JsonObject>

    @POST("api/v1/examenes")
    suspend fun guardarExamen(@Body examen: JsonObject): JsonObject

    @GET("api/v1/examenes/paciente/{rut}")
    suspend fun obtenerExamenesPorRut(@Path("rut") rut: String): List<JsonObject>

    companion object {
        val instance: OftAppBackendApi by lazy {
            Retrofit.Builder()
                .baseUrl("http://10.0.2.2:8080/")
                .addConverterFactory(GsonConverterFactory.create())
                .build()
                .create(OftAppBackendApi::class.java)
        }
    }
}
