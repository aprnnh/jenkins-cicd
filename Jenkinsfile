pipeline {
    agent any

    triggers {
        // check GitHub for new commits every minute
        pollSCM('* * * * *')
    }

    environment {
        IMAGE = "myapp:${BUILD_NUMBER}"
    }

    stages {
        stage('Build') {
            steps {
                sh 'docker build -t $IMAGE .'
            }
        }
        stage('Test') {
            steps {
                sh 'docker run --rm $IMAGE python -m unittest -v'
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker rm -f myapp || true'
                sh 'docker run -d --name myapp -p 5000:5000 $IMAGE'
                sh 'sleep 3'
                sh '''docker exec myapp python -c "import urllib.request; print(urllib.request.urlopen('http://localhost:5000').read().decode())"'''
            }
        }
    }

    post {
        success { echo 'Deployed. Open http://localhost:5000' }
        failure { echo 'Pipeline failed. Check the console output above.' }
    }
}
