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
                echo 'Creating simple package'
                script {
                    if (isUnix()) {
                        sh '''
                        mkdir -p dist
                        tar -czf dist/calculator-1.0.0.tar.gz calculator.py test_calculator.py README.md
                        ls -la dist/
                        echo "Package created: calculator-1.0.0.tar.gz"
                        '''
                    } else {
                        bat '''
                        if not exist dist mkdir dist
                        copy calculator.py dist\\
                        copy test_calculator.py dist\\
                        copy README.md dist\\
                        dir dist
                        echo "Files copied to dist folder successfully"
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