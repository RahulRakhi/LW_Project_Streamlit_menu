# Use the official Apache HTTP Server base image
FROM httpd:2.4

# Copy your website files into the container
# Assuming your website files are in a folder named 'public-html' next to the Dockerfile
COPY  autofillnumber.html /usr/local/apache2/htdocs/

# Expose port 80 to the host
EXPOSE 80

# The Apache server starts automatically by default in the httpd image, so no CMD needed
