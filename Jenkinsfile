pipeline {
  agent any
  environment {
    TEST_API_BASE_URL = 'http://api-gateway:8080'
  }
  stages {
    stage('Install') {
      steps { sh 'python3 -m pip install -r requirements.txt || true' }
    }
    stage('Tests') {
      steps { sh 'pytest -q --alluredir=allure-results' }
    }
    stage('Allure HTML') {
      steps {
        sh '''
          curl -fsSL https://github.com/allure-framework/allure2/releases/download/2.30.0/allure-2.30.0.tgz -o /tmp/allure.tgz
          tar -xzf /tmp/allure.tgz -C /tmp
          /tmp/allure-2.30.0/bin/allure generate allure-results -o allure-report --clean
        '''
      }
    }
  }
  post {
    always { archiveArtifacts artifacts: 'allure-results/**,allure-report/**', allowEmptyArchive: true }
  }
}