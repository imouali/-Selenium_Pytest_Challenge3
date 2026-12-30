pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/imouali/-Selenium_Pytest_Challenge3.git'
            }
        }

        stage('Test') {
            steps {
                bat '"C:\\Users\\imouali\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" -m pytest -v --junitxml=report.xml'
            }
        }
    }

    post {
        always {
            junit 'report.xml'
        }
    }
}