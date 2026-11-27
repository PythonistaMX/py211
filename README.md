
Depuración, pruebas y TDD en Python

## Entorno de trabajo

El repositorio incluye `.devcontainer/` para **GitHub Codespaces** y para [contenedores de desarrollo](https://containers.dev/) de *Visual Studio Code*, con *Python* 3.12 y las dependencias fijadas en `requirements.txt`. *Jupyter* corre dentro del contenedor. No se usa una máquina virtual.

En la página del repositorio, el menú *Code* permite crear un *Codespace*. En *VS Code*, elige **Reopen in Container**.

La imagen instala *Xvfb* (servidor *X* virtual) y *Google Chrome*, y añade *Docker* dentro del contenedor (*feature* `docker-in-docker` 4.1.3). Los cuadernos 19 (*Xvfb*), 20 (*Selenium* con *Chrome* en modo *headless*) y 27-28 (*Jenkins* en un contenedor) se ejecutan en ese entorno.

*Jenkins* se levanta con *Docker Compose* desde `src/27/docker-compose.yml`, usando la imagen oficial *LTS* `jenkins/jenkins:lts-jdk21` fijada por digest. La interfaz queda en `http://127.0.0.1:8080`. La contraseña inicial del administrador se lee en tiempo de ejecución desde el contenedor (`docker compose -f src/27/docker-compose.yml exec -T jenkins cat /var/jenkins_home/secrets/initialAdminPassword`) y no debe guardarse en el repositorio ni en las salidas de un cuaderno.
