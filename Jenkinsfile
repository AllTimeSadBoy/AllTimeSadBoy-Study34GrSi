pipeline {
    agent any
    
    environment {
        // Явно указываем путь к Python
        PATH = "C:\\Python313\\Scripts;C:\\Python313;${env.PATH}"
    }
    
    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/alltimesadboy/Study34GrSi.git'
            }
        }

        stage('Python version') {
            steps {
                bat 'python --version'
                bat 'pip --version'
            }
        }

        stage('Install deps') {
            steps {
                bat 'python -m pip install --upgrade pip'
                bat 'pip install pytest'
                // Проверим, есть ли requirements.txt
                bat 'if exist requirements.txt (pip install -r requirements.txt) else (echo No requirements.txt)'
            }
        }

        stage('Run tests') {
            steps {
                bat 'pytest -q'
            }
        }
    }
}