`head()` method dumps any frame (objects) in a short form:
* optional `prefix` usind in full-tree [[Dump]]
* `type` class/type marker as string
* `value` primitive [[implementation language]] type
* `id` field is a pointer to frame: frames can have equal `type`/`value` but can be differerent objects

```Python
class Frame:
    def head(self,prefix):
        return '%s<%s:%s> @%x' %(prefix,self.type,self.value,id(self))
```
