**Toontown Realms**
================

Toontown Realms is a sandbox interpretation of Toontown Online.

This Open Source release is based on an in-development version of what was supposed to be Beta 2. 
Incomplete, unreleased features are in this codebase, such as Sellbot Showdown, Prop Hunt, Dreamy Drive, and a new cog system. Most of these are very incomplete.

The code quality of this project is also generally poor.

While it's open source, this is not an _actively_ developed project by the Realms Team.
Pull Requests that improve, update, finish, or fix any aspect of the game are welcome.



**Panda3D**
================

Toontown Realms uses a unique version of Panda3D. 
https://github.com/ttoff/panda3d

**Mario Mode (libsm64)**
===============

Type `~mario` in chat (or use the on-screen Mario/Toon button next to the laff meter) to swap your Toon for Mario
running on real Super Mario 64 physics (and again to swap back).

This requires building [libsm64](https://github.com/libsm64/libsm64) and supplying your own SM64 US ROM - see
[`libsm64/README.md`](libsm64/README.md) for setup, controls and details. Nothing from Nintendo is included.

Because other players' Marios can't be shown without it, the client asks for libsm64 + the ROM before connecting
(`sm64-required 0` in `config/general.prc` bypasses this check). The `astron/dclass/ttoff.dc` file gained the
`setMarioMode` / `setMarioState` / `setMarioReaction` fields, so the Astron, UberDOG, AI and client must all run from
this updated source.

**Credits**
================

Toontown Realms uses multiple open source and/or reverse-engineered components. These include:

* [Astron](https://github.com/Astron/Astron)
* [Panda3D](https://github.com/panda3d/panda3d) (More specifically, the modified Astron Panda3D which can be found [here](https://github.com/Astron/panda3d))
* [libtoontown](https://github.com/darktohka/libtoontown)
* [Pypperoni](https://github.com/Pypperoni/pypperoni)
* [Anesidora](https://github.com/satire6/Anesidora) (More of a Disney source code leak than open source, but it has become really helpful)
* Reverse-engineered Toontown Online client/server source code is property of The Walt Disney Company.
