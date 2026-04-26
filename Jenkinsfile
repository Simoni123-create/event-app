pipeline {
    agent any

    stages {

        stage('Pull Code') {
            steps {
                git 'https://github.com/yourrepo/event-app.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t event-app .'
            }
        }

        stage('Run Test Cases') {
            steps {
                bat 'pytest'
            }
        }

        stage('Build Status') {
            steps {
                echo 'Build Successful'
            }
        }
    }
}