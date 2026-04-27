# 🚀 Guía Rápida: TinyMyo en Jupyter Notebook

## ¿Qué acabo de descargar?

```
TinyMio/
├── TinyMyo/                    ← Modelo clonado de Hugging Face
├── Aprende_TinyMyo.ipynb      ← Notebook educativo (ABRE ESTO)
└── INICIO_RAPIDO.md           ← Este archivo
```

---

## ⚡ Primeros Pasos (5 minutos)

### 1. Abre Jupyter Notebook

```powershell
# En PowerShell, navega a la carpeta
cd e:\Python\BitXoma\TinyMio

# Inicia Jupyter
jupyter notebook
```

Esto abrirá tu navegador con la interfaz de Jupyter.

### 2. Abre el Notebook Educativo

- Busca `Aprende_TinyMyo.ipynb` en la lista
- Haz clic para abrirlo
- ¡Empieza a aprender!

### 3. Ejecuta las Celdas

En Jupyter:
- **Shift + Enter**: Ejecuta la celda actual
- **Ctrl + Enter**: Ejecuta sin ir a la siguiente
- **Alt + Enter**: Ejecuta e inserta nueva celda

---

## 📚 Estructura del Notebook

El notebook tiene estos pasos:

| Paso | Tema | Duración |
|------|------|----------|
| 1 | Importar librerías | 2 min |
| 2 | Explorar archivos | 2 min |
| 3 | Leer configuración | 3 min |
| 4 | **Cargar el modelo** ⭐ | 5 min |
| 5 | Explorar arquitectura | 3 min |
| 6 | Preparar datos | 3 min |
| 7 | **Hacer predicción** ⭐ | 2 min |
| 8 | Entender Transformers | 5 min |
| 9 | Consejos de aprendizaje | 2 min |

**Tiempo total**: 15-20 minutos

---

## 💡 Consejos Prácticos

### ✅ HAZLO:
- **Experimenta**: Cambia valores y observa qué pasa
- **Lee los comentarios**: Cada celda explica qué hace
- **Corre paso a paso**: No corras todo de una vez
- **Toma notas**: Escribe lo que aprendes
- **Googlea**: Si algo no entiendes, busca

### ❌ NO HAGAS:
- No corras todo de una vez sin leer
- No cierres el notebook si hay error (lee el error!)
- No confundas `sequence_length` con `num_channels`

---

## 🎯 Metas de Aprendizaje

Después de ejecutar el notebook, deberías entender:

- [ ] Cómo cargar modelos de Hugging Face
- [ ] Qué es un Transformer
- [ ] Qué son dimensiones de entrada/salida
- [ ] Cómo funciona un modelo de EMG
- [ ] Por dónde continuar aprendiendo

---

## 🐛 Si Algo No Funciona

### Error: "No module named 'transformers'"
```powershell
pip install transformers --upgrade
```

### Error: "TinyMyo directory not found"
- Verifica que estés en `e:\Python\BitXoma\TinyMio`
- El folder `TinyMyo/` debe existir (se clonable)

### Error: "CUDA out of memory"
- Esto es normal si tienes GPU débil
- El modelo funcionará en CPU (más lento pero funciona)

### Jupyter no abre navegador
```powershell
# Copia la URL que te da Jupyter y ábrela manualmente
# Debería ser algo como: http://localhost:8888/?token=xxx
```

---

## 📖 Recursos para Aprender Más

**Videos (30-60 min cada uno):**
- 3Blue1Brown - Neural Networks: https://www.youtube.com/watch?v=aircAruvnKk
- Hugging Face Course: https://huggingface.co/course/

**Documentación (léela mientras programas):**
- PyTorch docs: https://pytorch.org/docs/
- Transformers: https://huggingface.co/docs/transformers/

**Datasets para Practicar:**
- Ninapro: http://ninapro.org/
- CapgMyo: http://www.cs.jhu.edu/~coh/code/CapgMyo/

---

## 🎓 Próximos Pasos Después del Notebook

### Semana 1-2:
1. Ejecuta el notebook 3 veces
2. Modifica valores y observa cambios
3. Lee el README.md de TinyMyo

### Semana 3-4:
1. Aprende PyTorch básico
2. Entiende Transformers en profundidad
3. Busca papers sobre TinyMyo

### Semana 5+:
1. Intenta fine-tuning con tus datos
2. Implementa aplicaciones reales
3. Contribuye a la comunidad

---

## 🤝 ¿Necesitas Ayuda?

- **En VS Code**: Usa Copilot Chat (Ctrl+Shift+I)
- **En Hugging Face**: Abre un issue en PulpBio/TinyMyo
- **En Discord**: Únete a comunidades de Hugging Face
- **En YouTube**: Busca "TinyMyo EMG" o "Transformer tutorial"

---

## ✨ Recuerda

**"El mejor aprendizaje viene del error"**

Rompe cosas (de forma segura), lee los errores, aprende, repite.

¡Buena suerte en tu viaje de aprendizaje! 🚀
