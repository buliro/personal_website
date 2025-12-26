![site logo](./core/static/core/media/lbwhite.svg)

# Prerequisites
* Docker version 28.0.1

# Installation guide

## Running the Django app on Docker
`cd /path/to/project/root`

Make sure you have the file `.env` with the correct value.

Run the command below to start the app container.

`docker build --build-arg DATA_VERSION=2.0.0 --build-arg GIT_COMMIT=$(git rev-parse HEAD)`

`docker compose --env-file .env up -d`

Confirm that the container is running using the ps command

`docker ps`

Output similar to the following should appear.

```
CONTAINER ID   IMAGE                     COMMAND                  CREATED         STATUS         PORTS                               NAMES
4266cb3a60bd   personal_website-lb-web   "sh -c 'python manag…"   6 minutes ago   Up 6 minutes   0.0.0.0:8000->8000/tcp              django-container
f224faa46914   mysql:8.0                 "docker-entrypoint.s…"   6 minutes ago   Up 6 minutes   0.0.0.0:3306->3306/tcp, 33060/tcp   mysql8-container
```
Use the stop command to stop the container. 

`docker stop <the-container-ids>`

Once the container has stopped, you can remove it by using the rm command.

`docker rm -f <the-container-ids>`

# License
Licensed under the [3-clause BSD license](https://en.wikipedia.org/wiki/BSD_licenses#3-clause_license_.28.22Revised_BSD_License.22.2C_.22New_BSD_License.22.2C_or_.22Modified_BSD_License.22.29)
