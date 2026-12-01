package com.losdebuggers.oftapp.data

import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory
import com.losdebuggers.oftapp.BuildConfig
object ExamenRetrofit {
    // Teléfono físico: IP de tu PC en la red WiFi (ipconfig), NO localhost ni 10.0.2.2
    //"http://192.168.1.50:8080/"
    private const val BASE_URL = BuildConfig.API_BASE_URL

    val api: ExamenApi by lazy {
        Retrofit.Builder()
            .baseUrl(BASE_URL)
            .addConverterFactory(GsonConverterFactory.create())
            .build()
            .create(ExamenApi::class.java)
    }
}