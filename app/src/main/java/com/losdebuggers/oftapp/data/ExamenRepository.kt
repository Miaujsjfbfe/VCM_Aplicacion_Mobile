package com.losdebuggers.oftapp.data

import java.io.IOException
import retrofit2.HttpException

class ExamenRepository(private val api: ExamenApi = ExamenRetrofit.api) {

    suspend fun guardar(examen: ExamenDto): Result<ExamenDto> {
        return try {
            Result.success(api.crear(examen))
        } catch (e: IOException) {
            Result.failure(Exception("Sin conexión con el servidor"))
        } catch (e: HttpException) {
            Result.failure(Exception("Error del servidor (${e.code()})"))
        }
    }

    suspend fun todos(): Result<List<ExamenDto>> {
        return try {
            val lista = api.listarTodos().toList()
            Result.success(lista)
        } catch (e: IOException) {
            Result.failure(Exception("Sin conexión con el servidor"))
        } catch (e: HttpException) {
            Result.failure(Exception("Error del servidor (${e.code()})"))
        }
    }



}