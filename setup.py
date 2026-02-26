from setuptools import setup, find_packages

setup(
  name = 'handyman',
  version = '2.0.0',
  description = 'Useful functions',
  url = 'https://github.com/gfleetwood/handyman',
  author = 'gfleetwood',
  packages = find_packages(),
  license = 'MIT',
  zip_safe = False,
  #entry_points = {'console_scripts': ['cmd = handyman.cmd:main']}
)
