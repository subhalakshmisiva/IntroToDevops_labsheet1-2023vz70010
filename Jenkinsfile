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
        
        stage('Setup') {
            steps {
                echo 'Installing dependencies'
                script {
                    if (isUnix()) {
                        sh '''
                        # Download and install pip
                        curl -s https://bootstrap.pypa.io/get-pip.py -o get-pip.py
                        python3 get-pip.py --user --quiet
                        
                        # Add user bin to PATH and install dependencies
                        export PATH=$PATH:$HOME/.local/bin
                        python3 -m pip install --user pytest wheel setuptools --quiet
                        
                        # Verify installations
                        python3 -m pip --version
                        python3 -m pytest --version
                        '''
                    } else {
                        bat '''
                        curl -s https://bootstrap.pypa.io/get-pip.py -o get-pip.py
                        python get-pip.py --user --quiet
                        python -m pip install pytest wheel setuptools --quiet
                        python -m pip --version
                        python -m pytest --version
                        '''
                    }
                }
                echo 'Dependencies installed successfully'
            }
        }
        
        stage('Test') {
            steps {
                echo 'Running unit tests with pytest'
                script {
                    if (isUnix()) {
                        sh '''
                        export PATH=$PATH:$HOME/.local/bin
                        python3 -m pytest test_calculator.py -v
                        '''
                    } else {
                        bat 'python -m pytest test_calculator.py -v'
                    }
                }
                echo 'Unit tests completed successfully'
            }
        }
        
        stage('Package') {
            steps {
                echo 'Packaging the application into wheel file'
                script {
                    if (isUnix()) {
                        sh '''
                        export PATH=$PATH:$HOME/.local/bin
                        
                        # Clean any existing dist directory
                        rm -rf dist build *.egg-info
                        
                        # Create wheel package
                        python3 setup.py bdist_wheel
                        
                        # Verify the wheel file is created
                        ls -la dist/
                        echo "Wheel file created:"
                        find dist/ -name "calculator-1.0.0*.whl" -type f
                        '''
                    } else {
                        bat '''
                        if exist dist rmdir /s /q dist
                        if exist build rmdir /s /q build
                        if exist *.egg-info rmdir /s /q *.egg-info
                        
                        python setup.py bdist_wheel
                        
                        echo "Contents of dist folder:"
                        dir dist
                        '''
                    }
                }
                echo 'Packaging completed - calculator-1.0.0.whl created'
            }
        }
    }
    
    post {
        always {
            echo 'Pipeline execution completed'
            script {
                if (isUnix()) {
                    sh '''
                    echo "Final workspace contents:"
                    ls -la
                    echo "Dist folder contents:"
                    ls -la dist/ 2>/dev/null || echo "No dist folder"
                    '''
                } else {
                    bat '''
                    echo "Final workspace contents:"
                    dir
                    echo "Dist folder contents:"
                    dir dist 2>nul || echo "No dist folder"
                    '''
                }
            }
        }
        success {
            echo 'Pipeline executed successfully!'
            echo 'calculator-1.0.0.whl package created successfully!'
        }
        failure {
            echo 'Pipeline execution failed!'
        }
    }
}