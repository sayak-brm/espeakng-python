import setuptools

with open("README.md", "r", encoding="utf-8") as rm:
    long_description = rm.read()

setuptools.setup(
    name="espeakng",
    version="1.1.0",
    author="Sayak B",
    author_email="me@sayakb.com",
    description="An eSpeak NG TTS binding for Python3",
    long_description=long_description,
    long_description_content_type="text/markdown",
    keywords=["tts", "espeak", "speakng", "espeakng", "speech"],
    url="https://sayak-brm.github.io/espeakng-python/",
    project_urls={
        "Source": "https://github.com/sayak-brm/espeakng-python",
        "Changelog": "https://github.com/sayak-brm/espeakng-python/blob/master/CHANGELOG.md",
        "Issues": "https://github.com/sayak-brm/espeakng-python/issues",
    },
    packages=setuptools.find_packages(),
    extras_require={
        "loader": ["espeakng-loader>=0.2.4,<0.3"],
        "test": ["pytest>=7"],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3 :: Only",
        "License :: OSI Approved :: GNU General Public License v3 (GPLv3)",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Operating System :: Microsoft :: Windows",
        "Operating System :: POSIX :: Linux",
        "Operating System :: MacOS",
    ],
    python_requires=">=3.9",
)
