package com.losdebuggers.oftapp.data
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch

data class ExamenUiState(
    val examenes: List<ExamenDto> = emptyList(),
    val cargando: Boolean = false,
    val error: String? = null
)

class ExamenViewModel(
    private val repo: ExamenRepository = ExamenRepository()
) : ViewModel() {

    private val _state = MutableStateFlow(ExamenUiState())
    val state: StateFlow<ExamenUiState> = _state.asStateFlow()

    fun cargarTodos() = viewModelScope.launch {
        _state.update { it.copy(cargando = true, error = null) }
        repo.todos()
            .onSuccess { lista -> _state.update { it.copy(examenes = lista, cargando = false) } }
            .onFailure { e -> _state.update { it.copy(cargando = false, error = e.message) } }
    }

    fun guardarExamen(examen: ExamenDto, onExito: () -> Unit) = viewModelScope.launch {
        _state.update { it.copy(cargando = true, error = null) }
        repo.guardar(examen)
            .onSuccess {
                _state.update { it.copy(cargando = false) }
                onExito()
            }
            .onFailure { e -> _state.update { it.copy(cargando = false, error = e.message) } }
    }
}