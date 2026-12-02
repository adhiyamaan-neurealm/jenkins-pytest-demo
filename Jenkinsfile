pipeline {
    agent any

    stages {
        stage('Test') {
            steps {
                bat '''
                    python -m venv .venv
                    .venv\\Scripts\\activate.bat
                    pip install --upgrade pip
                    pip install -r requirements.txt
                    pytest --junitxml=test-results.xml
                '''
            }
            post {
                always {
                    junit testResults: 'test-results.xml', allowEmptyResults: false
                    bat 'rmdir /s /q .venv'
                }
            }
        }
    }
}