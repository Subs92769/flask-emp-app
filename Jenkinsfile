
pipeline {

    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/YOUR_USERNAME/flask-employee-app.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m pip install -r requirements.txt
                '''
            }
        }

        stage('Run Flask Application') {
            steps {
                sh '''
                    nohup python3 app.py > flask.log 2>&1 &
                    sleep 5
                    curl -f http://localhost:5000/health
                '''
            }
        }
    }

    post {

        success {
            echo 'Flask application started successfully!'
        }

        failure {
            echo 'Flask application deployment failed!'
        }

        always {
            echo 'Jenkins pipeline execution completed.'
        }
    }
}
