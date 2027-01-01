pipeline {

    agent {
        docker {
            image 'python:3.12-bookworm'
            args '-u root:root'
        }
    }

    options {
        skipDefaultCheckout(true)
    }

    stages {

        stage('Install Git') {
            steps {
                sh '''
                    apt-get update
                    apt-get install -y git
                '''
            }
        }

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/Subs92769/flask-emp-app.git'
            }
        }

        stage('Check Python') {
            steps {
                sh '''
                    python --version
                    pip --version
                '''
            }
        }

        stage('Create Virtual Environment') {
            steps {
                sh '''
                    python -m venv venv
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    ./venv/bin/python -m pip install --upgrade pip
                    ./venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run Flask Application') {
            steps {
                sh '''
                    ./venv/bin/python -m py_compile app.py

                    ./venv/bin/python app.py > flask.log 2>&1 &
                    APP_PID=$!

                    trap 'kill $APP_PID 2>/dev/null || true' EXIT

                    sleep 5

                    curl -f http://localhost:5000/health
                '''
            }
        }
    }

    post {
        success {
            echo 'Flask application executed successfully!'
        }

        failure {
            echo 'Pipeline execution failed!'
        }

        always {
            echo 'Jenkins pipeline execution completed.'
        }
    }
}
