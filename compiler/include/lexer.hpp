#pragma once
#include <vector>
#include <string>
#include <tuple>
#include <fstream>
#include <iostream> 
#include <algorithm>

namespace lexer{

    using Token = std::tuple<std::string, std::string>;
    using Tokens = std::vector<Token>;

    const std::array<char, 11> DELIMITED_CHARS = { ';', '=', '<', '>', '(', ')', '{', '}', '\n', ' ', ','};

    const std::array<std::string, 8> SYMBOLS = {";", "{", "}", "(", ")", "[", "]", ","};

    const std::array<std::string, 5> KEYWORDS = {"func", "while", "for", "if", "return"};

    const std::array<std::string, 3> DATATYPES = {"int", "str", "bool"};

    const std::array<std::string, 4> OPERATORS = {"<", "=", "!", ">"};


    template <class T, size_t N>
    bool Is_In(std::array<T, N> arr, T value);

    std::string Get_Token_Type(Token token);

    std::string Get_Token_Value(Token token);

    bool Is_Literal(std::string str);

    // Logic for getting next `Token`
    Token Get_Next_Token(std::string delimited_string);

    Tokens Lex_File(std::string file_path);

}


