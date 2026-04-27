# 📋 Ejercicios Prácticos: TinyMyo

Después de ejecutar `Aprende_TinyMyo.ipynb`, haz estos ejercicios para consolidar tu aprendizaje.

---

## ✏️ Ejercicio 1: Explorar Cambios de Parámetros

**Objetivo**: Entender cómo afectan los parámetros al modelo

### Tarea:
En el notebook, en el Paso 6 (Preparar Datos de Entrada), modifica estos valores y observa qué sucede:

```python
# Experimenta con estos valores:
num_channels = 4        # Intenta: 2, 4, 8, 16
sequence_length = 50    # Intenta: 10, 50, 100, 200
batch_size = 1          # Intenta: 1, 2, 4, 8
```

### Preguntas:
1. ¿Qué pasa si usas `num_channels = 2`?
2. ¿Hay un máximo de `sequence_length`?
3. ¿Cuál es el efecto de aumentar `batch_size`?
4. ¿Cuántos parámetros tiene el modelo con diferentes valores de entrada?

---

## ✏️ Ejercicio 2: Normalizar Datos

**Objetivo**: Entender por qué normalizamos datos antes de pasar al modelo

### Código:
Añade este código en una nueva celda después del Paso 6:

```python
# Normalización de datos
import numpy as np

# Datos sin normalizar
data_raw = np.random.randn(2, 100, 8) * 1000  # Valores muy grandes

# Método 1: Normalización Z-score
mean = data_raw.mean()
std = data_raw.std()
data_zscore = (data_raw - mean) / std

# Método 2: Normalización Min-Max
min_val = data_raw.min()
max_val = data_raw.max()
data_minmax = (data_raw - min_val) / (max_val - min_val)

# Comparar
print(f"Raw:     Min={data_raw.min():.2f}, Max={data_raw.max():.2f}")
print(f"Z-score: Min={data_zscore.min():.2f}, Max={data_zscore.max():.2f}")
print(f"Min-Max: Min={data_minmax.min():.2f}, Max={data_minmax.max():.2f}")

# Intenta procesar con el modelo
input_tensor = torch.from_numpy(data_zscore.astype(np.float32))
model.eval()
with torch.no_grad():
    output = model(input_tensor)
```

### Preguntas:
1. ¿Por qué los modelos prefieren datos normalizados?
2. ¿Cuál es la diferencia entre Z-score y Min-Max?
3. ¿El modelo funciona mejor con datos normalizados?

---

## ✏️ Ejercicio 3: Procesamiento de Señales Básico

**Objetivo**: Entender características básicas de señales EMG

### Código:
```python
import numpy as np
import matplotlib.pyplot as plt

# Generar señal EMG simulada
t = np.linspace(0, 1, 1000)  # 1 segundo, 1000 muestras
# Emular contracción muscular: onda seno + ruido
emg_signal = np.sin(2 * np.pi * 5 * t) + 0.5 * np.random.randn(1000)

# Características típicas de EMG:
print("📊 Características de la Señal EMG:")
print(f"  RMS (Root Mean Square): {np.sqrt(np.mean(emg_signal**2)):.4f}")
print(f"  MAV (Mean Absolute Value): {np.mean(np.abs(emg_signal)):.4f}")
print(f"  Max: {np.max(emg_signal):.4f}")
print(f"  Min: {np.min(emg_signal):.4f}")

# Visualizar (si tienes matplotlib instalado)
try:
    plt.figure(figsize=(12, 3))
    plt.plot(t, emg_signal)
    plt.xlabel('Tiempo (s)')
    plt.ylabel('Amplitud (μV)')
    plt.title('Señal EMG Simulada')
    plt.grid(True)
    plt.show()
except:
    print("⚠️  Para visualizar, instala: pip install matplotlib")
```

### Preguntas:
1. ¿Qué es RMS y por qué es importante en EMG?
2. ¿Cómo se vería una señal real de EMG?
3. ¿Cuál es la diferencia entre ruido y señal real?

---

## ✏️ Ejercicio 4: Comparar Modelos

**Objetivo**: Entender diferencias entre modelos

### Tarea:
1. Va a Hugging Face: https://huggingface.co/models?task=image-classification
2. Busca modelos: "vision transformer", "bert", "roberta"
3. Para cada uno, anota:
   - Número de parámetros
   - Tamaño en MB
   - Velocidad de inferencia (si está disponible)

### Pregunta:
¿Por qué TinyMyo es "tiny"? ¿Qué lo hace más pequeño que otros?

---

## ✏️ Ejercicio 5: Fine-tuning Básico

**Objetivo**: Prepararte para entrenar el modelo con tus datos

### Código (avanzado):
```python
import torch
from torch import nn
from torch.optim import Adam

# Supón que tienes datos etiquetados
# X_train: (n_samples, 100, 8)  <- datos EMG
# y_train: (n_samples,)           <- etiquetas (0, 1, 2, ...)

# Crear un clasificador simple encima de TinyMyo
class EMGClassifier(nn.Module):
    def __init__(self, model, num_classes):
        super().__init__()
        self.encoder = model
        self.classifier = nn.Linear(model.config.hidden_size, num_classes)
    
    def forward(self, x):
        # Obtener representación del modelo
        outputs = self.encoder(x)
        # Usar el último token como representación
        last_hidden = outputs[0][:, -1, :]
        # Clasificar
        logits = self.classifier(last_hidden)
        return logits

# (Este es solo un ejemplo de estructura)
```

---

## 📊 Ejercicio 6: Análisis de Errores

**Objetivo**: Aprender a depurar problemas

### Tarea:
Intenta ejecutar esto y describe el error:

```python
# Código intencional con error
wrong_input = torch.randn(2, 8)  # Falta una dimensión
output = model(wrong_input)
```

### Preguntas:
1. ¿Qué error recibiste?
2. ¿Qué dimensión falta?
3. ¿Cómo lo arreglaste?
4. ¿Dónde buscarías información sobre este error?

---

## 🎯 Ejercicio 7: Documentación Personal

**Objetivo**: Aprender a aprender por tu cuenta

### Tarea:
1. Abre el `config.json` de TinyMyo
2. Busca en Google cada parámetro: "transformer hidden_size", "num_hidden_layers"
3. Crea un documento con explicaciones:

```
Parámetro: hidden_size
Definición: 
Rango típico: 
Por qué importa: 
Ejemplo:
```

4. Haz esto con 5 parámetros

---

## 📚 Ejercicio 8: Busca Datasets

**Objetivo**: Prepararse para entrenar con datos reales

### Tarea:
1. Va a http://ninapro.org/
2. Descubre qué es Ninapro (¿qué datos tiene? ¿cuántos sujetos?)
3. Intenta descargar un pequeño dataset
4. Cargalo en Python:

```python
import scipy.io

# Cargar archivo .mat de Ninapro
data = scipy.io.loadmat('archivo.mat')
print(data.keys())  # ¿Qué contiene?
```

---

## 🏆 Ejercicio Bonus: Proyecto Personal

**Objetivo**: Aplicar todo lo aprendido

### Ideas:
- [ ] Crear un script que cargue TinyMyo automáticamente
- [ ] Visualizar qué hace el modelo interno
- [ ] Comparar predicciones con diferentes inputs
- [ ] Documentar todo en un README personal
- [ ] Publicar tu código en GitHub

---

## ✅ Checklist de Aprendizaje

Después de completar los ejercicios, verifica que entiendes:

- [ ] Qué es EMG y señales mioeléctricas
- [ ] Estructura de un modelo Transformer
- [ ] Cómo cargar y usar modelos de Hugging Face
- [ ] Importancia de normalización de datos
- [ ] Concepto de fine-tuning
- [ ] Diferencia entre training y evaluation mode
- [ ] Cómo leer y interpretar errores
- [ ] Dónde encontrar datasets públicos
- [ ] Pasos básicos para entrenar un modelo

---

## 🚀 Siguientes Pasos

Si completaste todos los ejercicios, estás listo para:

1. **Entrenar con datos reales**: Descarga un dataset público
2. **Fine-tuning**: Adapta TinyMyo a tu problema
3. **Desplegar**: Crea una aplicación con el modelo
4. **Contribuir**: Ayuda a la comunidad de Hugging Face

---

## 💬 ¿Necesitas Ayuda?

Si te atascas en algún ejercicio:
1. Lee el error completo (no solo la primera línea)
2. Busca el error en Google o StackOverflow
3. Lee la documentación oficial
4. Pregunta en comunidades de Hugging Face o PyTorch

**¡Recuerda: Los mejores programadores no saben todo, solo saben cómo encontrar respuestas!** 🧠

---

Última actualización: Abril 2026
