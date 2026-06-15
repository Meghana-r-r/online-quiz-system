pipeline {
    agent any

    stages {

        stage('Clone Repository') {
            steps {
                echo 'Cloning the code from GitHub...'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing Python packages...'
                bat 'pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                echo 'Running unit tests...'
                bat 'python -m pytest test_app.py -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image...'
                bat 'docker build -t online-quiz-system:latest .'
            }
        }

        stage('Deploy Container') {
            steps {
                echo 'Removing old container if it exists...'

                bat 'docker rm -f quiz-container >nul 2>&1'

                echo 'Starting new container on port 5001...'

                bat 'docker run -d --restart always --name quiz-container -p 5001:5000 online-quiz-system:latest'
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully!'
            echo 'Quiz app is running at http://localhost:5001'
        }

        failure {
            echo 'Pipeline failed. Check the logs above.'
        }
    }
}
