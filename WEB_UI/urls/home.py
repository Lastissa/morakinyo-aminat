"""
##################################
This handle direct call to the `/` of the page.
And also pages that do not have fixed children and are direct.
##################################
"""



from django.http import HttpResponse
from django.views import View

from SERVICES.config import About


class Home(View):
    def get(self, request):
        temp_holder =(
        f"""
        <!doctype html>
        <html lang="en">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Morakinyo Aminat Anjolaoluwa Portfolio</title>
            </head>
            <body>
                <h1>{About.full_name}</h1>
                <p>{About.about}</p>
                <ul>
                    <li>COMING: <a href="/COMING">Stacks & COMING</a></li>
                    <li>COMING: <a href="/projects">Projects</a></li>
                    <li>COMING: <a href="/contact">Contact</a></li>
                    <li>COMING: <a href="/education">Education</a></li>
                    <li>COMING: <a href="/blog">Blog</a></li>
                    <li>COMING: <a href="/CV">CV</a></li>
                    <li>COMING: <a href="/resume">Resume</a></li>
                </ul>
            </body>
        </html>

        """
            )
        
        return HttpResponse(temp_holder)