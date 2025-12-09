from setuptools import setup

package_name = 'kangjun_homework2_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/srv', ['srv/KangjunService.srv']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='kangjun',
    maintainer_email='your@email.com',
    description='Homework2 service client example',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'KangjunServer = kangjun_homework2_pkg.KangjunServer:main',
            'KangjunClient = kangjun_homework2_pkg.KangjunClient:main',
        ],
    },
)
