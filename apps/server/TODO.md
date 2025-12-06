- Tests to Write
  - Validation tests
    - An invalid future prop is rejected
    - You can't make a wager if you don't have enough points.
  - Game play
    - Ensure prop multipliers are updated
    - Ensure scoring follows formula
  - Groups
    - Should be able to join a group
  - Props
    - Structured prop evaluation, details, and prompt
- Code Clean up
  - Split settings into production/development
  - Run lint over all code
  - Find a sustainable way of handling webpack bundles.
- Documentation
  - Add a README.md
  - Improve docstrings
- Functionality
  - Add pending props -> approved prop flow

## Open Questions

- Can other people see your wagers (via API)?
- Can you change an prop after it has been created?

## Lack of Games on Server

It looks like the NFL API is responding with gzipped data. This means we can't decode it and everyone is sad.
Look at the update method in game. It's using urlopen without specifying that it can't accept gzip.
