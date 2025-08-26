#pragma once
#include <vector>
#include <map>
#include <any>


namespace parser
{
    class ActionNode {   
        public:
            ActionNode(std::vector<ActionNode*> children);

            // Gets the vector of pointers to `ActionNode` children 
            std::vector<ActionNode*> Get_Children();


        protected:
            std::vector<ActionNode*> m_children;
    };

    class ActionNodeNoReturn : ActionNode {
        public: 
            ActionNodeNoReturn(std::vector<ActionNode*> children);

            // Executes generated code
            virtual void Run() = 0;

    };

    template <class TYPE>
    class ActionNodeWithReturn : ActionNode {
        public: 
            ActionNodeWithReturn(std::vector<ActionNode*> children);

            // Executes generated code
            virtual Run() = 0;

    };



    class InitVar : ActionNodeNoReturn {
        InitVar();

        void Run();

    };



}