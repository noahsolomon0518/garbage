#include <iostream>
#include <lexer.hpp>
#include <tuple>
#include <symbol_table.hpp>


int main()
{
    lexer::Tokens tokens = lexer::Lex_File("test_file.txt");

    Table::SymbolTable table = Table::SymbolTable();

    int a = 0;

    table.Add_Element("a", a);


    std::cout << table.Get_Element<int>("a") << std::endl;



}