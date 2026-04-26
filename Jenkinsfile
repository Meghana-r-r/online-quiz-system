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
                sh 'pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                echo 'Running unit tests...'
                sh 'python -m pytest test_app.py -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image...'
                sh 'docker build -t online-quiz-system:latest .'
            }
        }

        stage('Run Docker Container') {
            steps {
                echo 'Stopping old container if exists...'
                sh 'docker stop quiz-container || true'
                sh 'docker rm quiz-container || true'
                echo 'Starting new container...'
                sh 'docker run -d -p 5000:5000 --name quiz-container online-quiz-system:latest'
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed! Quiz app is running on port 5000'
        }
        failure {
            echo 'Pipeline failed. Check the logs above.'
        }
    }
}
