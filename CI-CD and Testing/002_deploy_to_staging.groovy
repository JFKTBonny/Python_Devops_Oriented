// Script: 002_deploy_to_staging.groovy

// Jenkins pipeline that builds, tests and deploys the application to staging.
pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                git 'https://github.com/example/project.git'
            }
        }
        stage('Build') {
            steps {
                sh 'make build'
            }
        }
        stage('Test') {
            steps {
                sh 'make test'
            }
        }
        stage('Deploy to staging') {
            steps {
                sh 'python deploy.py staging'
            }
        }
    }
}
