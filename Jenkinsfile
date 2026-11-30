// Jenkinsfile - Guía 3.4.2: Actividad Documentación
// Estudiante: Martina Norambuena | Asignatura: OCY1102 - EA 3
// Pipeline: Build -> Test -> Generate Documentation -> Version Control -> Deploy
pipeline {
    agent any

    environment {
        IMAGE   = 'doc-app-342'
        DOC_URL = 'http://172.17.0.1:5001'
        REPO    = 'https://github.com/0kmango/documentacion-trazabilidad-342.git'
    }

    stages {

        stage('Build') {
            steps {
                echo '== ETAPA 1/5 Build: compilación del código fuente =='
                sh '''
                    python3 --version
                    python3 -m py_compile app.py
                    docker build -t $IMAGE:$BUILD_NUMBER -t $IMAGE:latest .
                '''
            }
        }

        stage('Test') {
            steps {
                echo '== ETAPA 2/5 Test: pruebas unitarias con pytest =='
                sh '''
                    mkdir -p reports
                    python3 -m pytest -v tests/ --junitxml=reports/test-results.xml
                '''
            }
        }

        stage('Generate Documentation') {
            steps {
                echo '== ETAPA 3/5 Generate Documentation: Doxygen =='
                sh '''
                    doxygen --version
                    doxygen Doxyfile
                    test -f docs/html/index.html || {
                        echo "ALERTA: no se generó docs/html/index.html"
                        exit 1
                    }
                    echo "Páginas HTML generadas: $(find docs/html -type f | wc -l)"
                    echo "Advertencias Doxygen: $(grep -c warning doxygen_warnings.log || true)"
                    if [ -s doxygen_warnings.log ]; then cat doxygen_warnings.log; fi
                '''
            }
        }

        stage('Version Control') {
            steps {
                echo '== ETAPA 4/5 Version Control: publicar documentación generada =='
                withCredentials([usernamePassword(credentialsId: 'github-doc-342',
                                                  usernameVariable: 'GIT_USER',
                                                  passwordVariable: 'GIT_TOKEN')]) {
                    sh '''
                        git config user.name "Jenkins CI - Martina Norambuena"
                        git config user.email "ci@doc342.local"
                        git add docs doxygen_warnings.log reports/test-results.xml
                        if git diff --cached --quiet; then
                            echo "Sin cambios de documentación en este build"
                        else
                            git commit -m "docs: actualizar documentación Doxygen (build #$BUILD_NUMBER)"
                            git push "https://$GIT_USER:$GIT_TOKEN@github.com/0kmango/documentacion-trazabilidad-342.git" HEAD:main
                            echo "Documentación versionada y subida a GitHub"
                        fi
                    '''
                }
            }
        }

        stage('Deploy') {
            steps {
                echo '== ETAPA 5/5 Deploy: despliegue en entorno de prueba =='
                sh '''
                    docker rm -f doc-app-342 >/dev/null 2>&1 || true
                    docker run -d --name doc-app-342 -p 5001:5000 $IMAGE:latest
                    sleep 6
                    curl -fsS "$DOC_URL/health"
                    echo
                    curl -fsS "$DOC_URL/saludo?nombre=Test"
                '''
            }
        }
    }

    post {
        always {
            script {
                env.BUILD_RESULT = currentBuild.currentResult
            }
            sh '''
                printf "Build: #%s\\nResultado: %s\\nFecha: %s\\nDocumentacion: docs/html/index.html\\nRepo: %s\\n" \
                    "$BUILD_NUMBER" "$BUILD_RESULT" "$(date -u '+%Y-%m-%d %H:%M UTC')" "$REPO" \
                    > notificacion_build.txt
            '''
            archiveArtifacts artifacts: 'docs/html/**,doxygen_warnings.log,notificacion_build.txt,reports/**',
                             allowEmptyArchive: true
            echo "== NOTIFICACIÓN: build #${BUILD_NUMBER} finalizó con resultado ${currentBuild.currentResult} =="
        }
        success {
            echo '== ALERTA (OK): documentación generada, versionada y desplegada correctamente =='
        }
        failure {
            echo '== ALERTA (FAIL): revisar warnings de Doxygen, pruebas y logs del build =='
        }
    }
}
