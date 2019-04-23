[[Marvin Minsky]]'s frame model was selected from longtime analysis of available approaches to knowledge representation and reasoning both for science and engineering knowledge (as a model domain), and software design (as a target code synthesis domain).
This object model lets to **mix** use of string-named **slots** and **ordered elements** in a single data entity, providing the best representation for [[knowledge representation]] and reasoning.

[[Frame model|https://ponyatov.quora.com/metaL-homoiconic-metaprogramming-language-based-on-Minsky-Frames-model]]

```Python
## base generic *frame* object
class Frame:
    ## construct generic *frame* object with given primitive `value`
    def __init__(self, V):
        ## type/class tag
        self.type  = self.__class__.__name__.lower()
        ## primitive value (implementation language type)
        self.value = V
        ## object attributes/slots
        self.attr  = {}
        ## nested elements = vector = stack
        self.nest  = []
```

Minsky’s frame model suggests the presence of *executable semantics*: some set of [[Active]] object classes can be executed in computing engine context. In result, we have the ability to do full-featured computing over graphs of interconnected frames, which has [[homoiconic]] nature and can represent both data and processing of this data in the same time.

All other frame types must be inherited from the base [[Frame]] and share a lot of behaviors:
* tree-like and short [[head]]er-only [[Dump]]
