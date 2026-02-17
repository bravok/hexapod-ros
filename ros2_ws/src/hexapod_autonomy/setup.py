from setuptools import find_packages, setup

package_name = "hexapod_autonomy"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", [f"resource/{package_name}"]),
        (f"share/{package_name}", ["package.xml"]),
        (f"share/{package_name}/launch", ["launch/autonomous_startup.launch.py"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Kris",
    maintainer_email="you@example.com",
    description="Autonomous operation bringup for Freenove Big Hexapod",
    license="MIT",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "startup_routine = hexapod_autonomy.startup_routine_node:main",
        ],
    },
)
