pipeline {
    agent any

    stages {
        stage('Checkout Source Code') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t devops-demo-app:latest .'
            }
        }

        stage('Run Docker Container') {
            steps {
                sh '''
                    docker rm -f devops-demo-app || true
                    docker run -d --name devops-demo-app -p 5000:5000 devops-demo-app:latest
                '''
            }
        }

        stage('Verify Application') {
            steps {
                sh 'docker ps --filter name=devops-demo-app'
                sh 'curl --fail http://localhost:5000/health'
            }
        }
    }

    post {
        success {
            echo 'Application built and deployed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check the console output for details.'
        }
    }
}
