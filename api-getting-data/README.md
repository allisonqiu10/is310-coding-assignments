# GETting Culture Across APIs: Pokémon

## Project Overview

For this assignment, I explored how Pikachu is represented across two different APIs: PokéAPI and Wikipedia's MediaWiki API. I chose Pokémon because I thought it would be interesting to look at how a video game character is documented through both technical game data and more general cultural information.

## APIs Used

**1. PokéAPI**

- URL: https://pokeapi.co/api/v2/pokemon/pikachu
- PokéAPI provides structured information about Pokémon, including their types, abilities, moves, and statistics.
- I retrieved Pikachu's Pokédex ID, height, weight, abilities, and type.

**2. Wikipedia MediaWiki API**

- URL: https://en.wikipedia.org/w/api.php
- Wikipedia's API allows users to retrieve information from encyclopedia articles.
- I retrieved Pikachu's article title, page ID, and introductory description, which discusses its creation, appearances across different media, and cultural significance.

## Connecting the Data

I used Pikachu as the common subject connecting both APIs. Both sources describe the same character, but they organize the information differently.

PokéAPI represents Pikachu primarily through game-related attributes, such as its Electric type and abilities like Static and Lightning Rod. Wikipedia provides a broader description, including who designed Pikachu, its appearances in games and other media, and its popularity as a cultural icon.

## Comparing the APIs

One major difference I noticed was how structured the information was. PokéAPI organizes information into specific categories that can be easily extracted using Python. Wikipedia also returns structured JSON, but the description itself is written as a paragraph rather than separated into individual attributes.

I also noticed that the two APIs prioritize different kinds of information. PokéAPI focuses on how Pikachu functions within Pokémon games, while Wikipedia explains its history and significance outside the games. This shows how the purpose of a database influences what information gets documented.

## Reflection

This assignment helped me understand that APIs are not just neutral collections of information. The way data is organized reflects what the people maintaining the database consider important. Even though both APIs contain information about Pikachu, they create different representations of the same character. Combining the two sources provides a more complete understanding of Pikachu as both a game character and a cultural icon.