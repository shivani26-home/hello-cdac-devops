pipeline {
    agent any
    options {
        timestamps()
        disableConcurrentBuilds()
    }
    environment {
        IMAGE_NAME = 'hello-cdac'
        DOCKERHUB_CREDENTIALS = 'dockerhub-credentials'
    }
    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'git rev-parse --short HEAD'
            }
        }
        stage('Python validation') {
            steps {
                sh '''
                    set -eu
                    python3 --version
                    python3 -m py_compile app.py
                    test -s app.py
                    echo "Python validation passed."
                '''
            }
        }
        stage('Build Docker image') {
            steps {
                script {
                    env.IMAGE_TAG = "${env.BUILD_NUMBER}"
                    env.FULL_IMAGE = "${env.DOCKERHUB_USERNAME}/${env.IMAGE_NAME}"
                }
                sh '''
                    set -eu
                    docker build -t "$FULL_IMAGE:$IMAGE_TAG" -t "$FULL_IMAGE:latest" .
                    docker image inspect "$FULL_IMAGE:$IMAGE_TAG" >/dev/null
                '''
            }
        }
        stage('Push image to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: "${DOCKERHUB_CREDENTIALS}",
                    usernameVariable: 'DH_USER',
                    passwordVariable: 'DH_TOKEN'
                )]) {
                    sh '''
                        set +x
                        printf '%s' "$DH_TOKEN" | docker login -u "$DH_USER" --password-stdin
                        docker push "$FULL_IMAGE:$IMAGE_TAG"
                        docker push "$FULL_IMAGE:latest"
                        docker logout
                    '''
                }
            }
        }
        stage('Deploy application') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: "${DOCKERHUB_CREDENTIALS}",
                    usernameVariable: 'DH_USER',
                    passwordVariable: 'DH_TOKEN'
                )]) {
                    sh '''
                        set -eu
                        set +x
                        printf '%s' "$DH_TOKEN" | docker login -u "$DH_USER" --password-stdin
                        export DOCKERHUB_USERNAME="$DH_USER"
                        export IMAGE_NAME="$IMAGE_NAME"
                        export IMAGE_TAG="$IMAGE_TAG"
                        docker compose pull
                        docker compose up -d --no-build
                        docker logout
                    '''
                }
            }
        }
        stage('Build verification') {
            steps {
                sh '''
                    set -eu
                    docker compose ps
                    for attempt in $(seq 1 15); do
                        if curl --fail --silent http://127.0.0.1:8000/health; then
                            echo
                            echo "Deployment verification passed."
                            exit 0
                        fi
                        sleep 2
                    done
                    echo "Application did not become healthy."
                    docker compose logs
                    exit 1
                '''
            }
        }
    }
    post {
        always {
            sh 'docker image ls || true'
        }
        success {
            echo 'Hello CDAC CI/CD pipeline completed successfully.'
        }
        failure {
            echo 'Pipeline failed. Review the stage console output.'
        }
    }
}
