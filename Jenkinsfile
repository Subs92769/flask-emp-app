pipeline {

    agent any

    options {
        disableConcurrentBuilds()
    }

    stages {

        stage('Create Virtual Environment') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv venv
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

        stage('Test Application') {
            steps {
                sh '''
                    ./venv/bin/python -m py_compile app.py
                '''
            }
        }

        stage('Run Flask Application') {
            steps {
                sh '''
                    ./venv/bin/python app.py > flask.log 2>&1 &

                    APP_PID=$!

                    trap 'kill $APP_PID 2>/dev/null || true' EXIT

                    echo "Waiting for Flask application..."

                    for i in $(seq 1 15); do

                        if curl -fsS http://localhost:5000/health; then
                            echo "Flask application is running!"
                            exit 0
                        fi

                        sleep 1
                    done

                    cat flask.log
                    exit 1
                '''
            }
        }
    }

    post {
        success {
            echo 'Flask application started and health check passed!'
        }

        failure {
            echo 'Pipeline execution failed!'
        }

        always {
            echo 'Jenkins pipeline execution completed!'
        }
    }
}
