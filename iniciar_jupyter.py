#!/usr/bin/env python3
"""
Script para iniciar Jupyter Notebook fácilmente
Ejecuta este archivo para empezar a aprender TinyMyo
"""

import subprocess
import sys
import os
from pathlib import Path


def main():
    """Inicia Jupyter Notebook de forma automática"""
    
    print("=" * 60)
    print("🚀 JUPYTER NOTEBOOK - TinyMyo")
    print("=" * 60)
    
    # Verificar que estamos en la carpeta correcta
    current_dir = Path.cwd()
    notebook_file = current_dir / "Aprende_TinyMyo.ipynb"
    
    if not notebook_file.exists():
        print(f"\n⚠️  ADVERTENCIA: No encuentro el notebook en {current_dir}")
        print("   El archivo debe estar en la carpeta actual")
        sys.exit(1)
    
    print(f"\n✅ Notebook encontrado: {notebook_file.name}")
    print(f"📂 Carpeta actual: {current_dir}\n")
    
    # Verificar librerías necesarias
    print("🔍 Verificando librerías...")
    required_packages = {
        'jupyter': 'Jupyter Notebook',
        'torch': 'PyTorch',
        'transformers': 'Transformers',
        'numpy': 'NumPy',
    }
    
    missing_packages = []
    for package, name in required_packages.items():
        try:
            __import__(package)
            print(f"  ✅ {name}")
        except ImportError:
            print(f"  ❌ {name} (no instalado)")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Faltan librerías: {', '.join(missing_packages)}")
        response = input("¿Instalarlas ahora? (s/n): ").strip().lower()
        if response == 's':
            print(f"\n📦 Instalando: {', '.join(missing_packages)}...")
            subprocess.run([sys.executable, '-m', 'pip', 'install', *missing_packages, '-q'])
            print("✅ Instalación completada\n")
        else:
            print("⚠️  El notebook podría no funcionar sin estas librerías\n")
    
    # Iniciar Jupyter
    print("=" * 60)
    print("🎓 Iniciando Jupyter Notebook...")
    print("=" * 60)
    print("\n💡 CONSEJOS:")
    print("   • Usa Shift+Enter para ejecutar celdas")
    print("   • Lee los comentarios en cada celda")
    print("   • Experimenta cambiando valores")
    print("   • Si hay error, léelo cuidadosamente\n")
    print("🌐 Se abrirá una ventana del navegador en unos segundos...\n")
    
    try:
        # Iniciar Jupyter
        subprocess.run(['jupyter', 'notebook', 'Aprende_TinyMyo.ipynb'])
    except FileNotFoundError:
        print("❌ Error: No se encontró 'jupyter'")
        print("   Intenta: pip install jupyter")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n✅ Jupyter cerrado correctamente")
        print("¡Hasta luego! 👋")


if __name__ == "__main__":
    main()
