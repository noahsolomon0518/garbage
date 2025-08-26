#include <parser.hpp>
#include <vector>
#include <map>
#include <any>


namespace parser
{
   



    ActionNode::ActionNode(std::vector<ActionNode*> children) 
    : m_children(children)
    {
    }

    // Gets the vector of pointers to `ActionNode` children 
    std::vector<ActionNode*> ActionNode::Get_Children()
    {
        return m_children;
    }

    ActionNodeNoReturn::ActionNodeNoReturn(std::vector<ActionNode*> children) 
    : ActionNode(children)
    {
    }


    template <class TYPE>
    ActionNodeWithReturn<TYPE>::ActionNodeWithReturn(std::vector<ActionNode*> children) 
    : ActionNode(children)
    {
    }



    InitVar::InitVar() 
    : ActionNodeNoReturn({})
    {
    }

    void InitVar::Run()
    {
    }








}