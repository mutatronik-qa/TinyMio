# TinyMyo y Hugging Face para Principiantes
## Parte 1: ¿Qué es TinyMyo?
TinyMyo es un modelo pequeño y eficiente de aprendizaje automático entrenado para:

Procesar señales mioeléctricas (EMG - actividad eléctrica muscular)
Clasificar gestos o movimientos corporales
Funcionar en dispositivos con recursos limitados (bajo consumo de memoria/CPU)
Es ideal para aplicaciones como:

Control de prótesis inteligentes
Interfaces cerebro-máquina
Brazaletes inteligentes con EMG

## Parte 2: Requisitos Previos
Antes de empezar, asegúrate de tener:

### 1. Python instalado (3.8+)
python --version

### 2. Git instalado
git --version

### 3. Librerías esenciales
pip install --upgrade pip
pip install huggingface-hub torch transformers numpy
pip install jupyter  # Opcional pero muy recomendado


## Parte 3: Clonar y Descargar el Modelo
Tienes dos opciones:

Opción A: Git Clone (descarga todo el repositorio)

git clone https://huggingface.co/PulpBio/TinyMyo
cd TinyMyo

Opción B: Descargar solo los archivos del modelo (más rápido)

'''
from huggingface_hub import snapshot_download
snapshot_download(repo_id="PulpBio/TinyMyo", local_dir="./TinyMyo")
'''

## Parte 4: Estructura del Repositorio
Después de clonar, encontrarás:

TinyMyo/
├── README.md                 # Documentación principal
├── model.safetensors         # Pesos del modelo
├── config.json              # Configuración del modelo
├── tokenizer.json           # Procesador de entrada (si aplica)
├── requirements.txt         # Dependencias
└── examples/                # Ejemplos de uso


## Parte 5: Cargar y Usar el Modelo

# Opción 1: Con transformers (más fácil)
from transformers import AutoModel, AutoTokenizer

model = AutoModel.from_pretrained("PulpBio/TinyMyo")
tokenizer = AutoTokenizer.from_pretrained("PulpBio/TinyMyo")

# Opción 2: Cargar localmente
model = AutoModel.from_pretrained("./TinyMyo")

# Hacer predicciones
inputs = tokenizer("texto_ejemplo", return_tensors="pt")
outputs = model(**inputs)

