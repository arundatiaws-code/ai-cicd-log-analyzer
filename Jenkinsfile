pipeline {
    agent any
    stages {
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t my-web-app .'
            }
        }
        stage('Run App Container') {
            steps {
                sh 'docker rm -f my-web-app || true'
                sh 'docker run -d --name my-web-app -p 5000:5000 my-web-app'
            }
        }
        stage('Test & AI Log Check') {
            steps {
                sh 'sleep 5'
                sh 'curl -s http://172.17.0.' + '1:5000/crash || true'
                withCredentials([string(credentialsId: 'groq-api-key', variable: 'GROQ_API_KEY')]) {
                    sh 'python3 ai_analyzer.py'
                }
            }
        }
    }
}
