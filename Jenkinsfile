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
                bat 'docker run --rm event-app python -m pytest'
            }
        }

        stage('Build Status') {
            steps {
                echo 'Build Successful'
            }
        }
    }
}