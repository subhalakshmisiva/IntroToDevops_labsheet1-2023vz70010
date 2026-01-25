pipeline {
    agent any
    
    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out code from SCM'
                checkout scm
                echo 'Code checkout completed'
            }
        }
        
        stage('Test') {
            steps {
                echo 'Running unit tests'
                script {
                    if (isUnix()) {
                        sh 'python3 -m pytest test_calculator.py -v'
                    } else {
                        bat 'python -m pytest test_calculator.py -v'
                    }
                }
                echo 'Unit tests completed'
            }
        }
        
        stage('Package') {
            steps {
                echo 'Packaging the application'
                script {
                    if (isUnix()) {
                        sh '''
                        python3 -m pip install wheel
                        python3 setup.py bdist_wheel
                        '''
                    } else {
                        bat '''
                        python -m pip install wheel
                        python setup.py bdist_wheel
                        '''
                    }
                }
                echo 'Packaging completed'
            }
        }
    }
    
    post {
        always {
            echo 'Pipeline execution completed'
        }
        success {
            echo 'Pipeline executed successfully!'
        }
        failure {
            echo 'Pipeline execution failed!'
        }
    }
}