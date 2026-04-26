pipeline {
    agent any

    stages {

        stage('Pull Code') {
            steps {
                git branch: 'main', url: 'https://github.com/Simoni123-create/event-app.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t event-app .'
            }
        }

        stage('Run Test Cases') {
            steps {
                bat '"C:\\Users\\Simoni Raghatate\\AppData\\Local\\Microsoft\\WindowsApps\\python.exe" -m pytest'
            }
        }

        stage('Build Status') {
            steps {
                echo 'Build Successful'
            }
        }
    }
}