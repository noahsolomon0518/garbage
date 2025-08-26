#include <vector>
#include <string>
#include <tuple>
#include <fstream>
#include <iostream> 
#include <algorithm>
#include <lexer.hpp>

namespace lexer{


    template <class T, size_t N>
    bool Is_In(std::array<T, N> arr, T value)
    {
        return std::find(arr.begin(), arr.end(), value) != arr.end();
    }

    std::string Get_Token_Type(Token token)
    {   
        return std::get<0>(token);
    }

    std::string Get_Token_Value(Token token)
    {   
        return std::get<1>(token);
    }

    bool Is_Literal(std::string str)
    {  
        // String literal
        if(*(str.begin()) == '\"' and *(str.end()-1) == '\"')
        {
            return true;
        }
        // Boolean literal
        else if(str == "true" or str == "false")
        {
            return true;
        }

        for (char const &c : str) 
        {
            if (std::isdigit(c) == 0 and c != '.') 
            {
                return false;
            }
        }

        // Number literal
        return true;

    }



    // Logic for getting next `Token`
    Token Get_Next_Token(std::string delimited_string)
    {
        if(Is_In(KEYWORDS, delimited_string))
        {
            return std::make_tuple("keyword", delimited_string);
        }
        else if(Is_In(DATATYPES, delimited_string))
        {
            return std::make_tuple("data_type", delimited_string);
        }
        else if(Is_In(OPERATORS, delimited_string))
        {
            return std::make_tuple("operator", delimited_string);
        }
        else if(Is_In(SYMBOLS, delimited_string))
        {
            return std::make_tuple("symbol", delimited_string);
        }
        else if(Is_Literal(delimited_string))
        {
             return std::make_tuple("literal", delimited_string);
        }
        return Token("reference", delimited_string);
    }

    Tokens Lex_File(std::string file_path)
    {
        std::ifstream file;
        file.open(file_path);

        Tokens all_tokens = Tokens();

        if(file.is_open())
        {
            char buffer;
            std::string delimited_string = "";
            std::string delimited_char_to_string = "";
            while (file)
            {
                file.get(buffer);
                // If inside string check for closing quotes
                if(delimited_string.find('\"')<delimited_string.length())
                {

                    if(buffer == '\"')
                    {
                        delimited_string += buffer;
                        all_tokens.push_back(Get_Next_Token(delimited_string));
                        delimited_string = "";

                    }
                    else
                    {
                        delimited_string += buffer;
                    }
                    continue;
                }

                
                if(Is_In(DELIMITED_CHARS, buffer))
                {
                    

                    // If the history string is not an empty then tokenize it
                    if(delimited_string != "")
                    {
                        all_tokens.push_back(Get_Next_Token(delimited_string));
                    }


                    // If the current 
                    if(buffer != '\n' and buffer != ' '){
                        delimited_char_to_string = "";
                        delimited_char_to_string += buffer;
                        all_tokens.push_back(Get_Next_Token(delimited_char_to_string));
                    }
                    delimited_string = "";
                }
                else
                {   
                    if(buffer != '\n' and buffer != ' ' and buffer != '\r')
                    {
                        delimited_string += buffer;
                    }
                    
                }
            } 
        }
        return all_tokens;
    }



}


