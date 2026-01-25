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
        
        stage('Install Dependencies') {
            steps {
                echo 'Installing Python dependencies'
                script {
                    if (isUnix()) {
                        sh '''
                        python3 -m pip install --user pytest wheel setuptools
                        '''
                    } else {
                        bat '''
                        python -m pip install pytest wheel setuptools
                        '''
                    }
                }
                echo 'Dependencies installed successfully'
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
                        python3 setup.py bdist_wheel
                        ls -la dist/
                        '''
                    } else {
                        bat '''
                        python setup.py bdist_wheel
                        dir dist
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