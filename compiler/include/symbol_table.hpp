#include <map>
#include <string>
#include <memory>
#include <variant>

namespace Table 
{

class SymbolTable {
    public:
        SymbolTable();

        // Adds a pointer to a `SymbolTableElement` to the hashmap
        template <class DATATYPE>
        void Add_Element(std::string name, DATATYPE& data_ptr);


        // Gets void ptr from `m_map` and casts it to type `DATATYPE`*
        template <class DATATYPE>
        DATATYPE& Get_Element(std::string name);

        


    protected:
        std::map<std::string, void*> m_map;

};

}