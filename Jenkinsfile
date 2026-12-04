
pipeline {
    agent any

    environment {
        DOCKER_IMAGE = 'mahreen33/cicd-build-prediction:latest'
    }

    stages {
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t "$DOCKER_IMAGE" .'
            }
        }

        stage('Push Docker Image') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKER_USERNAME',
                        passwordVariable: 'DOCKER_PASSWORD'
                    )
                ]) {
                    sh '''
                        set +x
                        export DOCKER_CONFIG=$(mktemp -d)
                        trap 'rm -rf "$DOCKER_CONFIG"' EXIT

                        echo "$DOCKER_PASSWORD" | docker login \
                            -u "$DOCKER_USERNAME" --password-stdin

                        docker push "$DOCKER_IMAGE"
                    '''
                }
            }
        }

        stage('Deploy Application') {
            steps {
                sh '''
                    mkdir -p test/output

                    docker compose up --force-recreate \
                        --abort-on-container-exit \
                        --exit-code-from inference

                    ls -l test/output/
                    head test/output/predictions.csv
                    wc -l test/output/predictions.csv
                '''

                archiveArtifacts artifacts: 'test/output/predictions.csv'
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
        }
        failure {
            echo 'CI/CD Pipeline failed!'
        }
    }
}
