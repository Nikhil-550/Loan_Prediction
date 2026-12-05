
pipeline {

    agent {
        label 'new'
    }

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Downloading source code from GitHub'
                checkout scm
            }
        }

        stage('Check Files') {
            steps {
                sh '''
                    echo "Checking project files..."
                    ls -la
                    test -f Dockerfile
                    test -f docker-compose.yml
                '''
            }
        }

        stage('Validate Docker Compose') {
            steps {
                echo 'Validating Docker Compose configuration'

                sh 'docker compose config --quiet'
            }
        }

        stage('Build Docker Images') {
            steps {
                echo 'Building application images'

                sh 'docker compose build'
            }
        }

        stage('Deploy Application') {
            steps {
                echo 'Deploying application'

                sh 'docker compose up -d --remove-orphans'
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                    echo "Checking running containers..."
                    docker compose ps

                    echo "Checking application logs..."
                    docker compose logs --tail=40
                '''
            }
        }
    }

    post {
        success {
            echo 'Application deployed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check Jenkins console output.'
            sh 'docker compose ps || true'
        }
    }
}
