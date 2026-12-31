// Pipeline para Jenkins instalado en Windows: usa bat en lugar de sh
pipeline {
    agent any

    environment {
        // El servicio de Jenkins no ve el Python instalado solo para el usuario, por eso va la ruta completa
        PYTHON = 'C:\\Users\\FERNANDO BECERRA\\AppData\\Local\\Programs\\Python\\Python314\\python.exe'
        // El archivo .env no se sube al repositorio: la conexion local (sin clave) se define aqui
        MONGO_URI = 'mongodb://localhost:27017'
        MONGO_DB = 'biblioteca27'
        PYTHONUTF8 = '1'
    }

    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Install') {
            steps {
                bat '"%PYTHON%" -m venv myenv'
                bat 'myenv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }
        stage('Run tests') {
            steps {
                // Valida la conexion con MongoDB
                bat 'myenv\\Scripts\\python.exe notebook\\connect.py'
            }
        }
    }
}
