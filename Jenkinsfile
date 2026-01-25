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
                echo 'Running unit tests (without pytest)'
                script {
                    if (isUnix()) {
                        sh '''
                        echo "Running basic Python tests..."
                        python3 test_calculator.py
                        echo "Tests completed successfully!"
                        '''
                    } else {
                        bat '''
                        echo "Running basic Python tests..."
                        python test_calculator.py
                        echo "Tests completed successfully!"
                        '''
                    }
                }
                echo 'Unit tests completed'
            }
        }
        
        stage('Package') {
            steps {
               sh '''
            . venv/bin/activate
            pip install wheel
            python3 setup.py bdist_wheel
        '''           }
        }
    }
    
    post {
        always {
            echo 'Pipeline execution completed'
            script {
                if (isUnix()) {
                    sh 'ls -la'
                } else {
                    bat 'dir'
                }
            }
        }
        success {
            echo 'Pipeline executed successfully!'
        }
        failure {
            echo 'Pipeline execution failed!'
        }
    }
}