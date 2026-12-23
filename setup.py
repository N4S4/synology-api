from setuptools import setup, find_packages

# read the contents of your README file
from os import path
this_directory = path.abspath(path.dirname(__file__))
with open(path.join(this_directory, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='synology-api',
    version='2027.1.0',
    packages=find_packages(exclude=['tests*']),
    license='MIT',
    description='Python Synology API Wrapper',
    long_description=long_description,
    long_description_content_type='text/markdown',
    install_requires=['requests', 'urllib3', 'setuptools',
                      'requests_toolbelt', 'tqdm', 'cryptography', 'treelib',
                      'noiseprotocol',
                      ],
    url='https://github.com/N4S4/synology-api',
    author='Renato Visaggio',
    author_email='synology.python.api@gmail.com'
)
