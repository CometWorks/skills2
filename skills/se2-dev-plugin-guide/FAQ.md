# FAQ

**Which C# version can I use?** Pulsar 2.5 compiles plugin sources with C# 15. Use syntax that your local SDK also supports.

**Can I use NuGet packages?** Yes, `net10.0` compatible ones, declared in `NuGetReferences`.

**Can I bring data files?** Yes, as assets. Implement `LoadAssets` in your `Plugin` class.

**Is there a server plugin template?** No. SE2 has no dedicated server yet.
