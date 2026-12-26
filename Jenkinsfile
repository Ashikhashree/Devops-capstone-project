
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r app/requirements.txt
                    .venv/bin/pip install pytest
                '''
            }
        }

        stage('Test') {
            steps {
                sh '.venv/bin/pytest test_app.py -v'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    pkill -f "flask --app app run" || true
                    mkdir -p "$WORKSPACE/jenkins-data"

                    cd app
                    DATA_DIR="$WORKSPACE/jenkins-data" \
                    JENKINS_NODE_COOKIE=dontKillMe \
                    nohup ../.venv/bin/flask --app app run \
                    --host=0.0.0.0 --port=5001 \
                    > "$WORKSPACE/app.log" 2>&1 &
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    sleep 5
                    curl -f http://localhost:5001
                    echo "$BUILD_NUMBER" > version.txt
                '''
                archiveArtifacts artifacts: 'app/**,version.txt'
            }
        }
    }
}
