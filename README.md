# Description

Make psig compatible with default thelounge.chat logs format, by
reformatting logs and using rbot format of psig.

# How to run

> Ensure you have docker and python3 installed.

If you have a file like bolhadev.log, the default value of the log is LOG_FNAME=bolhadev:

```
make psig
```

This will produces a `stats.html` in the current folder.

# Docker base image

I'm using the image produced by this Dockerfile: https://github.com/JohnPeel/docker-pisg/blob/master/Dockerfile
