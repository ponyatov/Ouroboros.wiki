# metaL

`metaL` is a [[FORTH]]-like **frame structure definition and command language** (DDL) was derived from classical [[FORTH]] to avoid a lot of low-level implementation problems like direct memory addressing, interfacing with external libraries, etc.

### `metaL` is not intended to be a programming language, you should especially note it.

The universe of the `metaL` system is a large extendable network of interconnected objects, which can be used to modify itself in a programmatic manner. We need to manipulate such a frame network, and the most simple and flexible way to do it is a Command Line Interface. In result, we need to have very simple command language, and [[FORTH]] is unbeatable in such a role.


[[FORTH]]-like command/scripting language for [[Frame]]-based [[metaprogramming]]

metaL inherits two structures from [[FORTH]]

* Data [[Stack]]
* global [[vocabulary]] in [[Dict]]

For commands [[interpreter]] it uses [[PLY]] library.

# `metaL` is not a programming language:

**The goal of `metaL`** is providing simple to implement and use **command interface** between a user and [[Frame]]-powered [[Knowledge Database]]. Using `metaL` you are not writing programs: you design frame graph structure using data [[stack|Stack]] and very simple postfix syntax. You also can use global [[vocabulary]] to hold frame constructs which can be addressed as slot names of a vocabulary frame.

### Executable definitions

To define new commands in `metaL` you can 
* use [[Seq]]ence as an anonymous executable frame, and 
* assign it to name in [[vocabulary]].

`metaL` has no colon definitions, its equivalent is [[Seq]]ence which runs in a global context.
