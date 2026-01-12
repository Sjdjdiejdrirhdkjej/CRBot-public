<!-- PROJECT LOGO -->
<h3 align="center">Clash Royale Bot</h3>

  <p align="center">
    Bot that plays Clash Royale and learns by playing games
    <br />
    <a href="https://github.com/krazyness/CRBot-public"><strong>Explore the docs »</strong></a>
    <br />
    <a href="https://github.com/krazyness/CRBot-public/issues/new?labels=bug&template=bug-report---.md">Report Bug</a>
    &middot;
    <a href="https://github.com/krazyness/CRBot-public/issues/new?labels=enhancement&template=feature-request---.md">Request Feature</a>
  </p>
</div>



<!-- TABLE OF CONTENTS -->
<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#prerequisites">Prerequisites</a></li>
        <li><a href="#installation">Installation</a></li>
      </ul>
    </li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>



<!-- ABOUT THE PROJECT -->
## About The Project

A Python-based Clash Royale AI bot that learns and improves through gameplay. This project aims to help others understand machine learning, reinforcement learning, and game automation in a practical context.

*(Disclaimer: This project is not affiliated with Supercell. Use at your own risk—automated gameplay may violate Clash Royale's Terms of Service.)*

<p align="right">(<a href="#readme-top">back to top</a>)</p>

### Built With

* [![PyTorch][PyTorch.org]][PyTorch-url]
* [![Docker][Docker.com]][Docker-url]
* [![Roboflow][Roboflow.com]][Roboflow-url]
* [![Python][Python.org]][Python-url]

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- GETTING STARTED -->
## Getting Started

### Prerequisites

*   Debian/Ubuntu
*   VSCode (or your preferred editor)
*   [Docker](https://www.docker.com/)
*   [Roboflow Account](https://www.roboflow.com/)
*   [Python 3.12+](https://www.python.org/downloads/)
*   All required Python packages:
    ```bash
    pip install -r requirements.txt
    ```

### Installation

1.  **Set up Roboflow:**
    *   Create a Roboflow account and a new workspace.
    *   Get your private API key.
        ![roboflow-tutorial](https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExNG1uNmtiaTAzamVvNnQwc2k3NDQzOXhzcmhxc2prZTBzM3U3YWY5YyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/1KLeC2gw8pimdhH61C/giphy.gif)

2.  **Clone the repository:**
    ```sh
    git clone https://github.com/krazyness/CRBot-public.git
    cd CRBot-public
    ```

3.  **Configure Environment Variables:**
    *   Copy `.env.example` to a new `.env` file.
    *   Open `.env` and add your Roboflow API key.
        ```bash
        cp .env.example .env
        # Now, edit .env to add your key
        ```

4.  **Fork Roboflow Workflows:**
    *   Fork both the [Troop Detection](https://app.roboflow.com/workflows/embed/eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ3b3JrZmxvd0lkIjoiTEx3TjlnOEduenBjWmVYSktKYzEiLCJ3b3Jrc3BhY2VJZCI6Ik5vVUlkM3gyYWRSU0tqaURrM0ZMTzlBSmE1bzEiLCJ1c2VySWQiOiJOb1VJZDN4MmFkUlNLamlEazNGTE85QUphNW8xIiwiaWF0IjoxNzUzODgxNTcyfQ.-ZO7pqc3mBX6W49-uThUSBLdUaCRzM9I8exfEu6-lo8) and [Card Detection](https://app.roboflow.com/workflows/embed/eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ3b3JrZmxvd0lkIjoiMEFmeVpSQ3FSS1dhV1J5QTFGNkciLCJ3b3Jrc3BhY2VJZCI6InJtZHNiY2xlU292aEEwNm15UDFWIiwidXNlcklkIjoiTm9VSWQzeDJhZFJTS2ppRGszRkxPOUFKYTVvMSIsImlhdCI6MTc1Mzg4MjE4Mn0.ceYp4JZoNSIrDkrX2vuc9or3qVakNexseYEgacIrfLA) workflows into your Roboflow account.
        ![Workspace-Fork-Tutorial](https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExM2g4NTZ2MDlkM3JpdGl5emgxNHc3ejJudTRiMDFnbXFkNmxnNzgyeSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/94yt100mNmhRIPRu3d/giphy.gif)

5.  **Update Workspace Names in `.env`:**
    *   In your forked workflows, find the workspace names and update them in your `.env` file.
    *   Your `.env` file should look like this:
        ```bash
        ROBOFLOW_API_KEY=your_actual_api_key_here
        WORKSPACE_TROOP_DETECTION=your-troop-workspace-name
        WORKSPACE_CARD_DETECTION=your-card-workspace-name
        ```

6.  **Start the Roboflow Inference Server:**
    *   Make sure Docker is running.
    *   In your terminal, install the `inference-cli` and start the server:
        ```bash
        pip install inference-cli
        inference server start
        ```
    *   Verify the server is running by opening [http://localhost:9001/](http://localhost:9001/). You should see the Roboflow Inference page.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- USAGE EXAMPLES -->
## Usage

This bot now operates by connecting to a game session that you start manually in your browser.

1.  **Log in to Clash Royale:**
    *   Open your web browser and navigate to a site that hosts Clash Royale (e.g., [cloudmoonapp.com](https://cloudmoonapp.com)).
    *   Log in to your account and start a new game.

2.  **Get the Game Session URL:**
    *   Once the game has loaded, copy the URL from your browser's address bar. This URL now represents your active game session.

3.  **Run the Bot:**
    *   Open your terminal and run the `train.py` script, providing the game session URL as an argument:
        ```bash
        python train.py --url "your_game_session_url_here"
        ```
    *   The bot will take over and start playing the game in a headless browser.

![Demo](https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExaXFtZmh1eG10amdidGhuMXBlb3dyaWZ3MjB5a2d6ZXluYXN6MTY0ZSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/SFDKIvtoRL1Og4S7fn/giphy.gif)

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- CONTRIBUTING -->
## Contributing

Contributions are what make the open source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

If you have a suggestion that would make this better, please fork the repo and create a pull request. You can also simply open an issue with the tag "enhancement".
Don't forget to give the project a star! Thanks again!

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- LICENSE -->
## License

Distributed under the project_license. See `LICENSE.txt` for more information.

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- CONTACT -->
## Contact

Brody Dai - itrytomakestuff99@gmail.com

Project Link: [https://github.com/krazyness/CRBot-public](https://github.com/krazyness/CRBot-public)

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- ACKNOWLEDGMENTS -->
## Acknowledgments

* [Best README Template](https://github.com/othneildrew/Best-README-Template)
* Mr. Foster, AP Computer Science teacher

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- MARKDOWN LINKS & IMAGES -->
<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->
[PyTorch.org]: https://img.shields.io/badge/pytorch-green?style=for-the-badge&logo=pytorch&link=https%3A%2F%2Fpytorch.org%2F
[PyTorch-url]: https://pytorch.org
[Docker.com]: https://img.shields.io/badge/Docker-yellow?style=for-the-badge&logo=Docker&link=https%3A%2F%2Fwww.docker.com%2F
[Docker-url]: https://www.docker.com/
[Roboflow.com]: https://img.shields.io/badge/Roboflow-gray?style=for-the-badge&logo=roboflow&link=https%3A%2F%2Fwww.roboflow.com%2F
[Roboflow-url]: https://www.roboflow.com/
[Python.org]: https://img.shields.io/badge/Python-white?style=for-the-badge&logo=python&link=https%3A%2F%2Fwww.python.org%2F
[Python-url]: https://www.python.org/
