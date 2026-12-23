// Script: 004_build_and_push_image.groovy

// Jenkins pipeline that builds a Docker image and pushes it to Docker Hub.
// Requires Docker on the agent and a 'docker-hub-creds' username/password
// credential in Jenkins.
pipeline {
    agent any
    stages {
        stage('Build image') {
            steps {
                sh 'docker build -t myapp:latest .'
            }
        }
        stage('Push image') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'docker-hub-creds', usernameVariable: 'DOCKER_USERNAME', passwordVariable: 'DOCKER_PASSWORD')]) {
                    // Single quotes: the shell expands the secrets, not Groovy.
                    // --password-stdin keeps the password out of the process list.
                    sh '''
                        echo "$DOCKER_PASSWORD" | docker login -u "$DOCKER_USERNAME" --password-stdin
                        docker tag myapp:latest "$DOCKER_USERNAME/myapp:latest"
                        docker push "$DOCKER_USERNAME/myapp:latest"
                    '''
                }
            }
        }
    }
}
