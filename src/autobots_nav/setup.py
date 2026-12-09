from glob import glob
from setuptools import find_packages, setup

setup(
    name='autobots_nav', version='0.1.0', packages=find_packages(),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/autobots_nav']),
        ('share/autobots_nav', ['package.xml']),
        ('share/autobots_nav/launch', glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'], zip_safe=True,
    maintainer='Aarav Shetty', maintainer_email='aaravs101@users.noreply.github.com',
    description='ROS 2 simulation learning tools.', license='UNLICENSED',
    entry_points={'console_scripts': [
        'sensor_monitor = autobots_nav.sensor_monitor:main',
        'timed_drive = autobots_nav.timed_drive:main',
    ]},
)
