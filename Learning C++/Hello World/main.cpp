#include <iostream>

using namespace std;



int variables(){
    string name = "Noah";
    cout << "My name is " << name << endl;
    return 0;
}

int different_variable_types(){
    char grade = 'A';
    string phrase = "Whats up";
    float number1 = 1.0002;
    double number2 = 1.0002123123123;
    cout << grade << " " << phrase << " " << number1 << " " << number2 << endl;
    return 0;
}

int stringStuff(){
    string str = "Hello world";
    cout << "Length of string is: " << str.length() << endl;     //length
    cout << "Is \"world\" in string variable? It starts at index " << str.find("world", 0) << endl;
    cout << "First 5 letters of string variable is: " << str.substr(0,5) << endl;
    return 0;
}

int numberStuff(){
    cout << 10/3 << endl;
    cout << 10/3.0 << endl;
    return 0;
}

int arrays(){

}

int main()
{
    variables();
    different_variable_types();
    stringStuff();
    numberStuff();
    return 0;
}


