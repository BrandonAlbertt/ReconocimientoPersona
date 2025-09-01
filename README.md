# 👤 Detector de Personas en Tiempo Real  

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python)  
![OpenCV](https://img.shields.io/badge/OpenCV-4.8%2B-green?logo=opencv)  
![License](https://img.shields.io/badge/License-MIT-yellow)  

Un sistema de reconocimiento facial en tiempo real desarrollado en **Python** que detecta e identifica personas usando **OpenCV** y **face_recognition**. El sistema muestra el nombre de rostros conocidos directamente sobre el video de la cámara.  

---

## ✨ Características
- 🔍 **Detección facial en tiempo real** con alta precisión  
- 👨‍👩‍👧‍👦 **Reconocimiento de personas** basado en imágenes de referencia  
- 🎯 **Interfaz visual intuitiva** con rectángulos y etiquetas identificadoras  
- ⚡ **Alto rendimiento** optimizado para ejecución en tiempo real  
- 📂 **Estructura modular** fácil de extender y personalizar  

---

## 📸 Demo  
![Demo](https://via.placeholder.com/600x400/4A7EC9/FFFFFF?text=Demo+de+Reconocimiento+Facial)  

> *(Reemplazar con una captura real del proyecto en funcionamiento)*  

---

## 📁 Estructura del Proyecto  

```
reco_rostro_camera/
│
├── 📂 data/
│   └── 📂 known_faces/          # Imágenes de rostros conocidos
│       ├── juan_perez.jpg       # Formato: nombre_apellido.ext
│       ├── maria_garcia.jpg
│       └── .gitkeep             # Mantiene la carpeta en Git
│
├── 📂 detector/                 # Módulos principales del sistema
│   ├── __init__.py              # Convierte la carpeta en paquete Python
│   ├── face_manager.py          # Gestión y carga de rostros conocidos
│   ├── recognizer.py            # Lógica de reconocimiento facial
│   └── camera.py                # Manejo de la cámara y video
│
├── main.py                      # Punto de entrada principal
├── requirements.txt             # Dependencias del proyecto
├── .gitignore                   # Archivos a ignorar en Git
└── .python-version              # Versión de Python utilizada
```

---

## 🚀 Comenzando  

### 🔧 Prerrequisitos  
- Python **3.11** o superior (recomendado)  
- Sistema operativo: Windows, Linux o macOS  
- Cámara web funcional  

---

### ⚙️ Instalación  

1. **Clonar el repositorio**  
```bash
git clone https://github.com/tu-usuario/detector-personas-tiempo-real.git
cd detector-personas-tiempo-real
```

2. **Configurar entorno virtual**  

```bash
# Linux/macOS
python3 -m venv .venv
source .venv/bin/activate

# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1
```

3. **Instalar dependencias**  
```bash
pip install -r requirements.txt
```

4. **Preparar datos de rostros conocidos**  
- Coloca imágenes en `data/known_faces/`  
- Usa el formato: `nombre_apellido.jpg` (o `.png`, `.jpeg`)  
- Ejemplo: `ana_gomez.jpg`, `carlos_rodriguez.png`  

---

### ▶️ Ejecución  

```bash
python main.py
```

> Presiona la tecla `q` para salir de la aplicación.  

---

## 🛠️ Uso Avanzado  

### ➕ Agregar nuevas personas  
1. Coloca una nueva imagen en `data/known_faces/`  
2. Usa un nombre descriptivo: `nombre_apellido.ext`  
3. Reinicia la aplicación para cargar los nuevos rostros  

### ⚙️ Personalizar el reconocimiento  
En `detector/recognizer.py`:  
```python
# Ajustar tolerancia (valores más bajos = más estricto)
TOLERANCE = 0.6

# Modificar el modelo de reconocimiento
MODEL = "hog"  # Alternativa: "cnn" (más preciso pero requiere GPU)
```

### 🎥 Ejecutar con cámara específica  
```bash
python main.py --camera 1
```

---

## 📊 Diagrama de Flujo  

```mermaid
flowchart TD
    A[Cámara] --> B[OpenCV captura frame]
    B --> C[Convierte a RGB]
    C --> D[face_recognition detecta rostros]
    D --> E[Comparar con rostros conocidos]
    E -->|Coincidencia| F[Mostrar nombre en pantalla]
    E -->|No coincide| G[Marcar como Desconocido]
```

---

## 🤝 Contribuir  

1. Haz fork del proyecto  
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)  
3. Haz commit (`git commit -m 'Add some AmazingFeature'`)  
4. Push (`git push origin feature/AmazingFeature`)  
5. Abre un Pull Request  

---

## 📝 Licencia  

Este proyecto está bajo la **Licencia MIT**.  
Consulta el archivo [LICENSE](LICENSE) para más detalles.  

---

## 🆘 Soporte  

Si encuentras problemas:  
- Verifica dependencias instaladas  
- Asegúrate de que tu cámara web funcione  
- Comprueba que las imágenes en `known_faces/` sean válidas  
- Abre un issue en GitHub  

---

## 🙏 Agradecimientos  
- **OpenCV** → visión por computadora  
- **face_recognition** → reconocimiento facial  
- **dlib** → algoritmos de machine learning  
