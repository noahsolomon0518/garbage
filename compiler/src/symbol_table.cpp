#include <symbol_table.hpp>

namespace Table 
{


    SymbolTable::SymbolTable()
    {
    }

    // Adds a pointer to a `SymbolTableElement` to the hashmap
    template <class DATATYPE>
    void SymbolTable::Add_Element(std::string name, DATATYPE& data)
    {
        void* ptr = &data;
        m_map[name] = ptr;
    }


    // Gets void ptr from `m_map` and casts it to type `DATATYPE`*
    template <class DATATYPE>
    DATATYPE& SymbolTable::Get_Element(std::string name)
    {

        void* ptr = m_map[name];
        DATATYPE* casted = static_cast<DATATYPE*>(ptr);
        return *casted;
    }
}
